\\ Residual coefficients for phi2 expansion (012333 form).
\\ c_j argmin k=0,7: residual term A_j + B_j*alpha, alpha=w^7/7 residue,
\\ alpha^2+alpha+3=0 over F7. Print A_j,B_j mod 7 for j on hull line.
default(parisize, "8G");
fac = getenv("FAC"); cen = eval(getenv("CENTER")); phi2 = eval(getenv("PHI2"));
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
G = subst(H, x, cen + x);
R = G; j = 0;
while(R != 0, qr = divrem(R, phi2); c = qr[2]; R = qr[1]; line = 210 - 15*j; a0 = polcoef(c, 0); a7 = polcoef(c, 7); print(fac, " j=", j, " line7v=", line, " v(a0)=", valuation(a0,7), " unit0=", if(7*valuation(a0,7) == line, lift(Mod(a0/7^(line/7), 7)), "-"), " v(a7)=", valuation(a7,7), " unit7=", if(7*valuation(a7,7)+7 == line, lift(Mod(a7/7^((line-7)/7), 7)), "-")); j++);
quit;
