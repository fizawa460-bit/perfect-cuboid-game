\\ alpha2 = q(u)^7/7, q(u) = (u-a)^2+b^2, root u = a+bi + w, v(w)=1/7.
\\ R(t) = Res_u(H(u), q(u)^7 - 7t) over Q; factorpadic at 7.
\\ Env: FAC, A, B, PREC. For center 1 (012333): A=1,B=0 gives q=(u-1)^2,
\\ alpha2 = w^14/7 -- NOT the same; use alpha.gp there. Here B<>0.
default(parisize, "8G");
fac = getenv("FAC"); a = eval(getenv("A")); b = eval(getenv("B")); prec = eval(getenv("PREC"));
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
q = (x-a)^2 + b^2;
t0 = gettime();
R = polresultant(H, q^7 - 7*y, x);
print(fac, " resultant deg=", poldegree(R), " time ", gettime(), "ms");
R = subst(R, y, x);
d = poldegree(R);
vk = vector(d+1, i, valuation(polcoef(R, i-1), 7));
vmin = vecmin(vk);
print(fac, " R coeff vmin=", vmin);
M = 7^(prec+50);
Rr = sum(k = 0, d, lift(Mod(polcoef(R, k) / 7^vmin, M)) * x^k);
fp = factorpadic(Rr, 7, prec);
print(fac, " factorpadic prec=", prec, " time ", gettime(), "ms nfac=", matsize(fp)[1]);
for(i = 1, matsize(fp)[1], hh = fp[i,1]; print(fac, "  factor deg=", poldegree(hh), " exp=", fp[i,2]); write(Str("afac2_", i, "_", fac), hh));
quit;
