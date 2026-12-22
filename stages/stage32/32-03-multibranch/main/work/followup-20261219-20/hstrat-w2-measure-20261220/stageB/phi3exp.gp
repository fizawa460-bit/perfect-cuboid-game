\\ Montes phi3 expansion for 012333: phi2=w^14+7w^7+147,
\\ phi3 = phi2^7 - 7^15*S, S lift of residual s0=2+2i (alpha=3+i).
\\ H = c0 + c1*phi3 + phi3^2. Print 7*v1(c_j), v1(w)=1/7.
default(parisize, "8G");
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, 1 + x);
phi2 = x^14 + 7*x^7 + 147;
for(sgn = 0, 1, S = 2 + (2-4*sgn)*I; phi3 = phi2^7 - 7^15*S; qr = divrem(G, phi3); c0 = qr[2]; qr2 = divrem(qr[1], phi3); c1 = qr2[2]; c2 = qr2[1]; print(fac, " S=", S, " deg c2=", poldegree(c2)); for(j = 0, 1, c = if(j == 0, c0, c1); vals = vector(poldegree(c)+1, i, 7*valuation(polcoef(c, i-1), 7) + (i-1)); mv = vecmin(vals); print(fac, "  j=", j, " 7*v1(c)=", mv, " argmin k=", select(k -> vals[k+1] == mv, [0..poldegree(c)]))));
quit;
