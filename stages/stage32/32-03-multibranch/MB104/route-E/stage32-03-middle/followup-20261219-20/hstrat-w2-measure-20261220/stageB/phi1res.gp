\\ Residual R(s) coefficients for phi1=q expansion, segment slope -1/7.
\\ Env FAC, PHI2=q. Print c_{7m} units (a+bu, u root of q mod7).
default(parisize, "8G");
fac = getenv("FAC"); phi2 = eval(getenv("PHI2")); top = eval(getenv("TOP"));
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
R = H; j = 0;
while(R != 0, qr = divrem(R, phi2); c = qr[2]; R = qr[1]; if(j % 7 == 0, v = (top - j) / 7; a0 = polcoef(c, 0); a1 = polcoef(c, 1); print(fac, " m=", j/7, " v=", v, " unit0=", if(valuation(a0,7) == v, lift(Mod(a0/7^v, 7)), "-"), " unit1=", if(valuation(a1,7) == v, lift(Mod(a1/7^v, 7)), "-"))); j++);
quit;
