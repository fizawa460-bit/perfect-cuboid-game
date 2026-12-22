\\ Montes phi2-adic expansion: G(w)=H(CENTER+w), phi2 given in x=w.
\\ Print points (j, 7*v1(c_j)) where v1(w)=1/7.
\\ Env: FAC, CENTER, PHI2 (gp expr in x).
default(parisize, "8G");
fac = getenv("FAC"); cen = eval(getenv("CENTER")); phi2 = eval(getenv("PHI2")); wt = eval(getenv("WEIGHT"));
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, cen + x);
print(fac, " deg=", dh, " phi2deg=", poldegree(phi2));
R = G; j = 0;
while(R != 0, qr = divrem(R, phi2); c = qr[2]; R = qr[1]; if(c == 0, print(fac, "  j=", j, " c=0"), vals = vector(poldegree(c)+1, i, 7*valuation(polcoef(c, i-1), 7) + wt*(i-1)); mv = vecmin(vals); print(fac, "  j=", j, " 7*v1(c)=", mv, " argmin k=", select(k -> vals[k+1] == mv, [0..poldegree(c)]))); j++);
quit;
