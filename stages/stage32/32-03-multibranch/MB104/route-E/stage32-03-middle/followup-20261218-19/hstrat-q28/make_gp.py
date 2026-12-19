import pickle
d=pickle.load(open('/tmp/q28/par.pkl','rb'))
par=d[1][5][1]; vars_=d[1][3]
def pol(coeffs,var='x'):
    return '+'.join(f'({c})*{var}^{i}' for i,c in enumerate(coeffs) if c)
lines=[]
lines.append('default(parisize,2000000000);')
lines.append(f'F={pol(par[0][1])};')
for name,e in zip(vars_,par[2]):
    lines.append(f'N_{name}={pol(e[0][1])}; D_{name}={e[1]};')
lines.append(r'''
print("deg F ",poldegree(F));
print("F sqfree gcd deg ",poldegree(gcd(F,deriv(F))));
Fp=deriv(F);
mk(name_num,den)=Mod(name_num,F)/(den*Mod(Fp,F));
a=mk(N_a,D_a); b=mk(N_b,D_b); c=mk(N_c,D_c); k=mk(N_k,D_k);
s0=mk(N_s0,D_s0); s1=mk(N_s1,D_s1); s2=mk(N_s2,D_s2); h=mk(N_h,D_h); y=mk(N_y,D_y);
print("eq lin ",-4*a-c-2*b-2*s2+h);
\\ check P-Q-k*C3^2*(X-h) coefficients via evaluating polynomial identity in X with Mod coeffs: use subst with variable X
\\ build with pol variable X: coefficients are Mod elements; gp polynomials in X
X='X;
P=k*(X-a)^4*(X-b)^2*(X-c); Q=X^2*(X-1); C3=X^3+s2*X^2+s1*X+s0;
Dpoly=P-Q-k*C3^2*(X-h);
print("Dpoly coeffs zero? ",[polcoef(Dpoly,i)==0 | i<-[0..7]]);
Fy=k*(y-a)^4*(y-b)^2*(y-c)+y^2*(y-1);
print("F(y)=0? ",Fy==0);
dFy=deriv(k*(X-a)^4*(X-b)^2*(X-c)+X^2*(X-1),X);
print("F'(y)=0? ",subst(dFy,X,y)==0);
ap=(a-c)/(b-c); bp=b*(a-c)/(a*(b-c)); cp=(a-c)*(b-1)/((b-c)*(a-1));
I=(a+ap)+2*(b+bp)+3*(c+cp);
print("computing minpoly I");
mI=minpoly(I); print("minpoly I deg ",poldegree(mI)); print("mI=",mI);
print("factor mI degs ",[poldegree(f) | f<-factor(mI)[,1]]);
write("minpoly_I.gp",mI);
print("computing minpoly a");
ma=minpoly(a); print("minpoly a deg ",poldegree(ma)); print("ma=",ma);
write("minpoly_a.gp",ma);
''')
open('/tmp/q28/minpoly.gp','w').write('\n'.join(lines)+'\n')
print('written',sum(len(l) for l in lines))
