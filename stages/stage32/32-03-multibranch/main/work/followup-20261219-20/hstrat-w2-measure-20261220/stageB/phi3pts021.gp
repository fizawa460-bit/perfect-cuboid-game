\\ 021333 Montes phi3 expansion points (j, 7*v1(c_j)), v1 via q-expansion.
\\ phi1=q=x^2+x+4, phi2=q^7-7(3+3i), phi3=phi2-7i.
default(parisize, "2G");
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
q = x^2 + x + 4;
phi3 = q^7 - 7*(3+3*I) - 7*I;
R = H; j = 0;
while(R != 0, qr = divrem(R, phi3); c = qr[2]; R = qr[1]; Rc = c; l = 0; best = 10^9; argl = []; while(Rc != 0, qrr = divrem(Rc, q); d = qrr[2]; Rc = qrr[1]; if(d != 0, mv = 7*min(valuation(polcoef(d,0),7), valuation(polcoef(d,1),7)) + l; if(mv < best, best = mv; argl = [l]); if(mv == best && argl[#argl] != l, argl = concat(argl, [l]))); l++); print(fac, " j=", j, " 7*v1(c)=", best, " argmin l=", argl); j++);
quit;
