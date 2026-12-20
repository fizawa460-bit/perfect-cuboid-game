\\ Residual psi3 coefficients: d0 = c_j mod phi2, argmin k=0,7.
\\ A_j = unit0 + unit7*a, a^2+a+3=0 over F7.
default(parisize, "8G");
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, 1 + x);
phi2 = x^14 + 7*x^7 + 147;
phi3 = phi2^7 - 7^15*(2 + 2*I);
qr = divrem(G, phi3); c0 = qr[2]; qr2 = divrem(qr[1], phi3); c1 = qr2[2];
for(j = 0, 1, c = if(j == 0, c0, c1); d = divrem(c, phi2)[2]; target = if(j == 0, 210, 105); a0 = polcoef(d, 0); a7 = polcoef(d, 7); z0 = a0 / 7^(target/7); z7 = a7 / 7^((target-7)/7); print(fac, " A", j, " unit0=", Mod(real(z0),7), "+", Mod(imag(z0),7), "i unit7=", Mod(real(z7),7), "+", Mod(imag(z7),7), "i"));
quit;
