\\ Diagnostics on cluster factor H: Newton polygon of H(1+w), disc valuation.
default(parisize, "4G");
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
print(fac, " deg=", dh);
G = subst(H, x, 1 + x);
pts = vector(dh+1, i, [i-1, valuation(polcoef(G, i-1), 7)]);
\\ lower hull
hull = List();
for(i = 1, dh+1, p = pts[i]; while(#hull >= 2 && (hull[#hull][2]-hull[#hull-1][2])*(p[1]-hull[#hull][1]) >= (p[2]-hull[#hull][2])*(hull[#hull][1]-hull[#hull-1][1]), listpop(hull)); listput(hull, p));
print(fac, " Newton hull (k,v)=", hull);
t0 = gettime();
print(fac, " v7(disc)=", valuation(poldisc(H), 7), " disc time ", gettime(), "ms");
quit;
