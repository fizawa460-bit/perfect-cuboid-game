\\ v2(c_j) via phi2-expansion of c_j (012333 Montes level 3).
default(parisize, "8G");
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, 1 + x);
phi2 = x^14 + 7*x^7 + 147;
phi3 = phi2^7 - 7^15*(2 + 2*I);
qr = divrem(G, phi3); c0 = qr[2]; qr2 = divrem(qr[1], phi3); c1 = qr2[2];
for(j = 0, 1, c = if(j == 0, c0, c1); R = c; l = 0; best = 10^9; argl = []; while(R != 0, qrr = divrem(R, phi2); d = qrr[2]; R = qrr[1]; if(d != 0, vals = vector(poldegree(d)+1, i, 7*valuation(polcoef(d, i-1), 7) + (i-1)); mv = vecmin(vals) + 15*l; if(mv < best, best = mv; argl = [l]); if(mv == best && argl[#argl] != l, argl = concat(argl, [l]))); l++); print(fac, " j=", j, " 7*v2(c)=", best, " argmin l=", argl));
quit;
