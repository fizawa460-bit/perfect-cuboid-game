#!/usr/bin/env python3
"""Per-cover reparametrised cover refinement for bad found legs:
choose 3 well-separated crit points as fixed, source Mobius to spread them."""
import glob, itertools, os
import numpy as np
from twist_hunt import load_system, Bvals
from mono_own import theta_of, to_system, System, mobius_poly, frame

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
rows={}
for f in sorted(glob.glob('refined_all674_*.txt')):
    for ln in open(f):
        t=ln.split(); rows[int(t[0])]=t[1:]
bad=sorted(i for i in rows if float(rows[i][-1][:20])>-4000 and i>=648)
print('bad found',bad)
def cs(z): return f'({z.real:.17g}+{z.imag:.17g}*I)'
BP=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
rng=np.random.default_rng(7)
target_fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
for idx in bad:
    u=sols[idx]
    p,q,c=S.unpack(u[None]); p,q,c=p[0],q[0],c[0]
    vals=np.polyval(p[::-1],c)/np.polyval(q[::-1],c)
    assign=[]
    for v in vals:
        d=[abs(v-b) if np.isfinite(b) else 1/max(abs(v),1e-30) for b in Bvals]
        assign.append(int(np.argmin(d)))
    uu=to_system(u,np.array(assign),c,S)
    p,q,c=S.unpack(uu[None]); p,q,c=p[0],q[0],c[0]
    # choose fixed crit indices maximizing min separation after transform to target_fixed
    best=None
    for combo in itertools.combinations(range(12),3):
        if len(set(assign[k] for k in combo))<3: continue
        # transform sending c[combo] to target_fixed: frame(z) maps? use mobius via frame inverse
        try:
            T=frame(c[list(combo)])@np.linalg.inv(frame(target_fixed))
        except np.linalg.LinAlgError:
            continue
        Ti=np.linalg.inv(T)
        cnew=(Ti[0,0]*c+Ti[0,1])/(Ti[1,0]*c+Ti[1,1])
        if not np.isfinite(cnew).all(): continue
        sep=min(abs(cnew[a]-cnew[b]) for a in range(12) for b in range(a))
        score=sep/(1+np.abs(cnew).max())
        if best is None or score>best[0]:
            best=(score,combo,T,cnew)
    score,combo,T,cnew=best
    print(idx,'fixed combo',combo,'score',score,'crit max',np.abs(cnew).max())
    P2,Q2=mobius_poly(p,T),mobius_poly(q,T)
    L2=rng.normal(size=16)+1j*rng.normal(size=16)
    x=np.concatenate([P2,Q2]); x=x/(x@L2)
    free=[k for k in range(12) if k not in combo]
    uinit=np.concatenate([x,cnew[free]])
    # equations: vars v1..16 coeffs, v17..25 free crit
    F=[None]*25; J=[['0']*25 for _ in range(25)]; row=0
    crit_expr={}
    for pos,k in enumerate(combo):
        crit_expr[k]=('const',target_fixed[pos])
    for pos,k in enumerate(free):
        crit_expr[k]=('var',16+pos)  # 0-based col
    for k in range(12):
        y=S.ys[k]; y0,y1=BP[y]
        kind,val=crit_expr[k]
        if kind=='const':
            cc=val
            for deriv in range(2):
                terms=[]
                for m in range(deriv,8):
                    mult=1
                    for t in range(deriv): mult*=m-t
                    coef=y1*mult*cc**(m-deriv)
                    if coef!=0: terms.append(f'{cs(coef)}*v[{m+1}]')
                    coef=-y0*mult*cc**(m-deriv)
                    if coef!=0: terms.append(f'{cs(coef)}*v[{m+9}]')
                F[row]='+'.join(terms)
                for m in range(deriv,8):
                    mult=1
                    for t in range(deriv): mult*=m-t
                    J[row][m]=cs(y1*mult*cc**(m-deriv))
                    J[row][m+8]=cs(-y0*mult*cc**(m-deriv))
                row+=1
        else:
            xi=val; xexpr=f'v[{xi+1}]'
            def Pexpr(cp,cq,deriv):
                terms=[]
                for m in range(deriv,8):
                    mult=1
                    for t in range(deriv): mult*=m-t
                    pw=m-deriv
                    xp=xexpr if pw==1 else (f'{xexpr}^{pw}' if pw>1 else '1')
                    if cp!=0: terms.append(f'{cs(cp*mult)}*v[{m+1}]*{xp}')
                    if cq!=0: terms.append(f'{cs(cq*mult)}*v[{m+9}]*{xp}')
                return '+'.join(terms)
            for deriv in range(2):
                F[row]=Pexpr(y1,-y0,deriv)
                for m in range(deriv,8):
                    mult=1
                    for t in range(deriv): mult*=m-t
                    pw=m-deriv
                    xp=xexpr if pw==1 else (f'{xexpr}^{pw}' if pw>1 else '1')
                    J[row][m]=f'{cs(y1*mult)}*{xp}'
                    J[row][m+8]=f'{cs(-y0*mult)}*{xp}'
                J[row][xi]=Pexpr(y1,-y0,deriv+1)
                row+=1
    F[row]='+'.join(f'{cs(L2[k])}*v[{k+1}]' for k in range(16))+'-1'
    for k in range(16): J[row][k]=cs(L2[k])
    fbody='; '.join(f'F[{i+1}]={F[i]}' for i in range(25))
    jbody='; '.join(f'J[{i+1},{j+1}]={J[i][j]}' for i in range(25) for j in range(25))
    # crit array expression in gp: crit[k] for k=1..12
    crit_gp=[]
    for k in range(12):
        kind,val=crit_expr[k]
        crit_gp.append(cs(val) if kind=='const' else f'v[{val+1}]')
    crit_str=','.join(crit_gp)
    init='['+','.join(cs(z) for z in uinit)+']~'
    gp=f"""allocatemem(2000000000);
default(realprecision,30);
n=25;
Ffun(v)={{my(F=vector(n)~); {fbody}; F}};
Jfun(v)={{my(J=matrix(n,n)); {jbody}; J}};
v={init};
precs=[30,40,50,60,80,100,130,170,220,300,400,550,750,1000,1400,2000,2800,3840,4500];
for(pi=1,#precs, default(realprecision,precs[pi]); v=vector(n,j,precision(v[j],precs[pi]))~; for(it=1,8, F0=Ffun(v); v=v-Jfun(v)^-1*F0); print("prec ",precs[pi]," res ",log(vecmax(abs(Ffun(v))))/log(10)));
Fres=Ffun(v); mm=vecmax(abs(Fres)); res=if(mm==0,-9999,log(mm)/log(10));
crit=[{crit_str}]~; p=v[1..8]; q=v[9..16]; ci=crit[7..9]; cmi=crit[10..12];
s0=-(p[7]-I*q[7])/(p[8]-I*q[8])-2*(ci[1]+ci[2]+ci[3]);
s1=-(p[7]+I*q[7])/(p[8]+I*q[8])-2*(cmi[1]+cmi[2]+cmi[3]);
Pv=sum(m=1,8,p[m]*s0^(m-1)); Qv=sum(m=1,8,q[m]*s0^(m-1));
Pd=sum(m=2,8,(m-1)*p[m]*s0^(m-2)); Qd=sum(m=2,8,(m-1)*q[m]*s0^(m-2));
dw=(Pd*Qv-Pv*Qd)/Qv^2; kk=(s0-s1)*(-I/2)*dw;
xr=vector(3,j,kk*(ci[j]-s0)/(ci[j]-s1)); yr=vector(3,j,kk*(cmi[j]-s0)/(cmi[j]-s1));
a2=-(xr[1]+xr[2]+xr[3]); a1=xr[1]*xr[2]+xr[1]*xr[3]+xr[2]*xr[3];
a0=-xr[1]*xr[2]*xr[3]; b0=-yr[1]*yr[2]*yr[3];
write("refined_reparam_{idx}.txt", {idx}, " ", real(a2), " ", imag(a2), " ", real(a1), " ", imag(a1), " ", real(a0), " ", imag(a0), " ", real(b0), " ", imag(b0), " ", res);
print("leg {idx} res ",res);
"""
    open(f'refine_reparam_{idx}.gp','w').write(gp)
print('written')
