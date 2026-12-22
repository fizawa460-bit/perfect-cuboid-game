\\ e/f via factorpadic over Q(i) (splits 98+98) + rnfinit relative deg98.
\\ Env FAC, CENTER, PREC.
default(parisize, if(getenv("MEM"), getenv("MEM"), "6G"));
default(parisizemax, if(getenv("MAXMEM"), getenv("MAXMEM"), "10G"));
fac = getenv("FAC"); cen = eval(getenv("CENTER")); prec = eval(getenv("PREC"));
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, cen + x);
t0 = gettime();
F = factorpadic(G, 7, prec);
print(fac, " factorpadic degrees=", vector(matsize(F)[1], i, poldegree(F[i,1])), " ", gettime()-t0, "ms");
K = nfinit(a^2+1);
for(idx = 1, matsize(F)[1], fac98 = F[idx,1]; d98 = poldegree(fac98); T = sum(k = 0, d98, Mod(real(truncate(polcoef(fac98, k))) + imag(truncate(polcoef(fac98, k)))*a, a^2+1) * x^k); print(fac, " factor", idx, " deg=", d98, " rnfinit start ", gettime(), "ms"); rnf = rnfinit(K, T); print(fac, " factor", idx, " rnfinit done ", gettime(), "ms"); dec = rnfidealprimedec(rnf, 7); print(fac, " factor", idx, " dec=", dec));
quit;
