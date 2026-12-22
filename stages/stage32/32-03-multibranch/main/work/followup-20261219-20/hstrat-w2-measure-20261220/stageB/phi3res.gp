\\ Residual psi3 coefficients A0,A1 in F49 = F7[a]/(a^2+a+3), a=3+i rep.
\\ c_j argmin terms k=7m: coeff unit * a^m, normalized by 7^(v1(c_j)).
default(parisize, "8G");
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, 1 + x);
phi2 = x^14 + 7*x^7 + 147;
S = 2 + 2*I;
phi3 = phi2^7 - 7^15*S;
qr = divrem(G, phi3); c0 = qr[2]; qr2 = divrem(qr[1], phi3); c1 = qr2[2];
a = Mod(3 + I, 7);
for(j = 0, 1, c = if(j == 0, c0, c1); target = if(j == 0, 210, 105); A = Mod(0, 7); for(m = 0, 13, k = 7*m; coeff = polcoef(c, k); if(7*valuation(coeff, 7) + k == target, z = coeff / 7^((target-k)/7); A += (Mod(real(z), 7) + Mod(imag(z), 7)*I) * a^m)); print(fac, " A", j, " = ", A, "  (a=3+i)"));
quit;
