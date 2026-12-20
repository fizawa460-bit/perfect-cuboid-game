\\ Residual polynomial of H(center+w) Newton segment, Env FAC, CENTER (gp expr).
default(parisize, "4G");
fac = getenv("FAC"); cen = eval(getenv("CENTER"));
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, cen + x);
pts = vector(dh+1, i, [i-1, valuation(polcoef(G, i-1), 7)]);
hull = List();
for(i = 1, dh+1, p = pts[i]; while(#hull >= 2 && (hull[#hull][2]-hull[#hull-1][2])*(p[1]-hull[#hull][1]) >= (p[2]-hull[#hull][2])*(hull[#hull][1]-hull[#hull-1][1]), listpop(hull)); listput(hull, p));
print(fac, " center=", cen, " Newton hull=", hull);
\\ residual coeffs on first segment if slope = -1/7
v0 = pts[1][2];
for(j = 0, dh\7, k = 7*j; c = polcoef(G, k); print(fac, "  j=", j, " k=", k, " v=", valuation(c, 7), " expected=", v0 - j, " unit=", if(valuation(c,7) == v0-j, lift(Mod(c/7^(v0-j), 7)), "-")));
quit;
