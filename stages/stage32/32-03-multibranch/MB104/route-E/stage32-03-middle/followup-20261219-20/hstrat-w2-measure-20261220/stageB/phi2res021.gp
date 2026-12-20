\\ Residual psi2 coefficients for 021333 phi2=q^7-7u expansion.
default(parisize, "8G");
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
phi2 = (x^2+x+4)^7 - 7*(3+3*I);
R = H; j = 0;
while(R != 0, qr = divrem(R, phi2); c = qr[2]; R = qr[1]; if(j == 0 || j == 7 || j == 14, v = (98 - 7*j) / 7; a0 = polcoef(c, 0); a7 = polcoef(c, 7); z0 = a0 / 7^v; z7 = a7 / 7^v; print(fac, " j=", j, " v=", v, " unit0=", Mod(real(z0),7), "+", Mod(imag(z0),7), "i unit7=", Mod(real(z7),7), "+", Mod(imag(z7),7), "i")); j++);
quit;
