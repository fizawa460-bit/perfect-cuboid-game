import sys
p=int(sys.argv[1]); ch=sys.argv[2]; L=sys.argv[3]
base=f'({ch},a)'; mp='minpoly=a^3+a+1;' if ch!='0' else 'minpoly=a^2+1;'
if p==7:
    V='r,c0,c1,c2,b,u,e0,e1,e2'; P='(x-r)*(x3+c2*x2+c1*x+c0)^2'; Q='x*(x-b)^2'; F1='P-L*Q-(x-u)*(x3+e2*x2+e1*x+e0)^2'; k1=2
    h='r*b*(r-b)*c0*e0*resultant(x3+c2*x2+c1*x+c0,diff(x3+c2*x2+c1*x+c0,x),x)*resultant(x3+e2*x2+e1*x+e0,diff(x3+e2*x2+e1*x+e0,x),x)*resultant(x3+c2*x2+c1*x+c0,x-b,x)'
else:
    V='r,s,t,u,v,w'; P='(x-r)*(x2+s*x+t)^2'; Q='x'; F1='P-L*Q-(x-u)*(x2+v*x+w)^2'; k1=1
    h='r*t*w*(s^2-4*t)*(v^2-4*w)*(r^2+s*r+t)'
nv=len(V.split(','))+1
print(f'''LIB "elim.lib";
ring R={base},(x,{V},z),dp; {mp}
proc coef_x(poly q, int d) {{ matrix C=coeffs(q,x); if (d+1>nrows(C)) {{ return(0); }} return(C[d+1,1]); }}
proc psc(poly f, poly g, int j) {{
  int n=deg(f,intvec(1,0:{nv})); int m=deg(g,intvec(1,0:{nv}));
  int N=n+m-2*j; matrix M[N][N]; int i; int c; poly q;
  for(i=0;i<m-j;i++){{ q=x^(m-j-1-i)*f; for(c=0;c<N;c++){{ M[i+1,c+1]=coef_x(q,n+m-j-1-c); }} }}
  for(i=0;i<n-j;i++){{ q=x^(n-j-1-i)*g; for(c=0;c<N;c++){{ M[m-j+i+1,c+1]=coef_x(q,n+m-j-1-c); }} }}
  return(det(M));
}}
poly L={L}; poly P={P}; poly Q={Q}; poly F1={F1}; poly H=P-Q;
ideal E; matrix C=coeffs(F1,x); int k; for(k=1;k<=nrows(C);k++){{E=E+C[k,1];}}
for(k=0;k<{k1};k++){{ E=E+psc(H,diff(H,x),k); }}
poly hh={h}*psc(H,diff(H,x),{k1});
E=E+(z*hh-1);
ring S={base},({V},z),dp; {mp}
ideal E=imap(R,E);
option(redSB);
int t0=timer; ideal GB=std(E);
print("dim"); print(dim(GB)); print("vdim"); print(vdim(GB));
quit;''')
