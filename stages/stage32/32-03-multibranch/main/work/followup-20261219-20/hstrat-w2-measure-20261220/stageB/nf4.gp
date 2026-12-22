\\ Local nfinit flag4 (no LLL reduction) on a factorpadic factor.
\\ Env FAC, MEM, MAXMEM.
default(parisize, if(getenv("MEM"), getenv("MEM"), "4G"));
default(parisizemax, if(getenv("MAXMEM"), getenv("MAXMEM"), "8G"));
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
print(fac, " deg=", dh);
t0 = gettime();
nf = nfinit([H, [7]], 4);
print(fac, " nfinit flag4 ", gettime()-t0, "ms");
pr = idealprimedec(nf, 7);
for(i = 1, #pr, print(fac, "  prime e=", pr[i][3], " f=", pr[i][4]));
quit;
