\\ alpha = w^7/7 where w = u - CENTER, H = cluster factor.
\\ R(t) = Res_w(H(CENTER+w), w^7 - 7t); factorpadic R at 7.
\\ Env: FAC, CENTER (gp expr), PREC.
default(parisize, "8G");
fac = getenv("FAC"); cen = eval(getenv("CENTER")); prec = eval(getenv("PREC"));
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, cen + x);
t0 = gettime();
R = polresultant(G, x^7 - 7*y, x);
print(fac, " resultant deg=", poldegree(R), " time ", gettime(), "ms");
R = subst(R, y, x);
\\ divide common 7-power, reduce coeffs mod 7^(prec+50)
d = poldegree(R);
vk = vector(d+1, i, valuation(polcoef(R, i-1), 7));
vmin = vecmin(vk);
print(fac, " R coeff vmin=", vmin);
M = 7^(prec+50);
Rr = sum(k = 0, d, lift(Mod(polcoef(R, k) / 7^vmin, M)) * x^k);
fp = factorpadic(Rr, 7, prec);
print(fac, " factorpadic prec=", prec, " time ", gettime(), "ms nfac=", matsize(fp)[1]);
for(i = 1, matsize(fp)[1], hh = fp[i,1]; print(fac, "  factor deg=", poldegree(hh), " exp=", fp[i,2]); write(Str("afac_", i, "_", fac), hh));
quit;
