\\ nfbasis([H,[7]],&dK): integral basis maximal at 7, print v7(dK).
\\ Env FAC, MEM, MAXMEM.
default(parisize, if(getenv("MEM"), getenv("MEM"), "4G"));
default(parisizemax, if(getenv("MAXMEM"), getenv("MAXMEM"), "8G"));
fac = getenv("FAC");
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
print(fac, " deg=", dh);
t0 = gettime();
B = nfbasis([H, [7]], &dK);
print(fac, " nfbasis ", gettime()-t0, "ms v7(dK)=", valuation(dK, 7));
quit;
