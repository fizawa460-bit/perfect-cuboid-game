import sys
ch=sys.argv[1]; L=sys.argv[2]
base = f'({ch},a)' if ch!='0' else '(0,a)'
mp = 'minpoly=a^3+a+1;' if ch!='0' else 'minpoly=a^2+1;'
print(f'''LIB "elim.lib"; LIB "primdec.lib";
ring R={base},(x,r,s,t,u,v,w,z),dp; {mp}
poly L={L};
poly P=(x-r)*(x2+s*x+t)^2;
poly F=P-L*x-(x-u)*(x2+v*x+w)^2;
matrix C=coeffs(F,x);
ideal E;
int k; for(k=1;k<=nrows(C);k++){{ E=E+C[k,1]; }}
poly G=P-x;
poly D=resultant(G,diff(G,x),x);
poly h=r*t*(s^2-4*t)*(r^2+s*r+t)*(v^2-4*w)*(u^2+v*u+w)*w*L*(L-1);
E=E+D+(z*h-1);
ideal E2=eliminate(E,x);
ring S={base},(r,s,t,u,v,w,z),dp; {mp}
ideal E=imap(R,E2);
option(redSB);
ideal G=std(E);
print("dim"); print(dim(G)); print("vdim"); print(vdim(G)); ideal Rr=radical(G); Rr=std(Rr); print("vdim radical"); print(vdim(Rr));
quit;''')
