# Wronskian formulation: W=P'Q-PQ' = 4*C*(x-b)^e*E*M ; E = double pts over L, M = over 1
import sys
p=int(sys.argv[1]); ch=sys.argv[2]; L=sys.argv[3]; sat=sys.argv[4] if len(sys.argv)>4 else 'z'
base=f'({ch},a)'; mp='minpoly=a^3+a+1;' if ch!='0' else 'minpoly=a^2+1;'
if p==7:
    V='r,c0,c1,c2,b,m,n'; C='x3+c2*x2+c1*x+c0'; Q='x*(x-b)^2'; Mx='x2+m*x+n'; extra='(x-b)'
    h='r*b*(r-b)*c0*resultant(C,diff(C,x),x)*resultant(C,x-b,x)*resultant(C,M,x)*(m^2-4*n)*resultant(E,M,x)*resultant(E,diff(E,x),x)*resultant(E,C,x)'
else:
    V='r,s,t,m'; C='x2+s*x+t'; Q='x'; Mx='x+m'; extra='1'
    h='r*t*(s^2-4*t)*(r^2+s*r+t)*resultant(C,M,x)*resultant(E,M,x)*resultant(E,diff(E,x),x)*resultant(E,C,x)*m'
nv=len(V.split(','))+1
zs=',z' if sat=='z' else ''
print(f'''LIB "elim.lib";
ring R={base},(x,{V}{zs}),dp; {mp}
proc lcx(poly f) {{ matrix Cc=coeffs(f,x); return(Cc[nrows(Cc),1]); }}
proc degx(poly f) {{ if(f==0){{return(-1);}} return(deg(f,intvec(1,0:{nv}))); }}
proc remm(poly f, poly g) {{ int dg=degx(g); while(degx(f)>=dg) {{ f=f-lcx(f)*x^(degx(f)-dg)*g; }} return(f); }}
proc quom(poly f, poly g) {{ int dg=degx(g); poly qq=0; poly t; while(degx(f)>=dg) {{ t=lcx(f)*x^(degx(f)-dg); qq=qq+t; f=f-t*g; }} return(qq); }}
poly L={L}; poly C={C}; poly P=(x-r)*C^2; poly Q={Q}; poly M={Mx};
poly W=diff(P,x)*Q-P*diff(Q,x);
poly Rr=quom(W,C*{extra}); Rr=Rr/lcx(Rr);
poly E=quom(Rr,M);
ideal Eq; matrix Cc;
Cc=coeffs(remm(Rr,M),x); int k; for(k=1;k<=nrows(Cc);k++){{Eq=Eq+Cc[k,1];}}
Cc=coeffs(remm(P-L*Q,E),x); for(k=1;k<=nrows(Cc);k++){{Eq=Eq+Cc[k,1];}}
Cc=coeffs(remm(P-Q,M),x); for(k=1;k<=nrows(Cc);k++){{Eq=Eq+Cc[k,1];}}
poly hh={h};
''' + (f'''Eq=Eq+(z*hh-1);
ring S={base},({V},z),dp; {mp}
ideal Eq=imap(R,Eq); option(redSB); ideal GB=std(Eq);
print("dim"); print(dim(GB)); print("vdim"); print(vdim(GB));
quit;''' if sat=='z' else f'''
ring S={base},({V}),dp; {mp}
ideal Eq=imap(R,Eq); poly hh=imap(R,hh); option(redSB); ideal GB=std(Eq); print("gb"); print(dim(GB));
GB=sat(GB,hh)[1]; print("dim"); print(dim(GB)); print("vdim"); print(vdim(GB));
quit;'''))
