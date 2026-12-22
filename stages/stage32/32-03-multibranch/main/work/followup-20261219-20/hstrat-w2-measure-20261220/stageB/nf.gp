\\ Local nfinit on a factorpadic factor: Env FAC=file.
default(parisize, if(getenv("MEM"), getenv("MEM"), "6G"));
default(parisizemax, if(getenv("MAXMEM"), getenv("MAXMEM"), "14G"));
fac = getenv("FAC");
t0 = gettime();
h = eval(concat(readstr(fac)));
dh = poldegree(h);
H = sum(k = 0, dh, truncate(polcoef(h, k)) * x^k);
print(fac, " deg=", dh, " read ", gettime(), "ms");
nf = nfinit([H, [7]]);
print(fac, " nfinit ", gettime(), "ms");
if(type(nf) == "t_VEC" && #nf == 2, nf = nf[1]);
pr = idealprimedec(nf, 7);
for(i = 1, #pr, print(fac, "  prime e=", pr[i][3], " f=", pr[i][4]));
quit;
