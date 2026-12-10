import sys
ch=sys.argv[1]; L=sys.argv[2]
base = f'({ch},a)'
mp = 'minpoly=a^3+a+1;' if ch=='5' else ('minpoly=a^3+a+1;' if ch=='7' else 'minpoly=a^2+1;')
# over inf (4,2,1): Q = x*(x-b)^2, deg P = 7 ; over 0 (2,2,2,1): P=(x-r)(x3+c2x2+c1x+c0)^2 ; over L (2,2,2,1): P-LQ=(x-u)(x3+e2x2+e1x+e0)^2
# over 1 (2,2,1,1,1): P-Q=(x2+m*x+n)^2 (x3+al*x2+be*x+ga)
print(f'''LIB "elim.lib"; LIB "primdec.lib";
ring R={base},(x,r,c0,c1,c2,b,u,e0,e1,e2,m,n,al,be,ga,z),dp; {mp}
poly L={L};
poly Q=x*(x-b)^2;
poly P=(x-r)*(x3+c2*x2+c1*x+c0)^2;
poly F1=P-L*Q-(x-u)*(x3+e2*x2+e1*x+e0)^2;
poly F2=P-Q-(x2+m*x+n)^2*(x3+al*x2+be*x+ga);
ideal E; matrix C=coeffs(F1,x); int k; for(k=1;k<=nrows(C);k++){{E=E+C[k,1];}}
C=coeffs(F2,x); for(k=1;k<=nrows(C);k++){{E=E+C[k,1];}}
poly h=r*b*c0*e0*(r-b)*resultant(x3+c2*x2+c1*x+c0,diff(x3+c2*x2+c1*x+c0,x),x)*resultant(x3+e2*x2+e1*x+e0,diff(x3+e2*x2+e1*x+e0,x),x)*(m^2-4*n)*resultant(x3+c2*x2+c1*x+c0,Q,x)*resultant(x2+m*x+n,x3+al*x2+be*x+ga,x);
E=E+(z*h-1);
ring S={base},(r,c0,c1,c2,b,u,e0,e1,e2,m,n,al,be,ga,z),dp; {mp}
ideal E=imap(R,E);
option(redSB);
ideal G=std(E);
print("dim"); print(dim(G)); print("vdim"); print(vdim(G));
ideal Rr=std(radical(G)); print("vdim radical"); print(vdim(Rr));
quit;''')
