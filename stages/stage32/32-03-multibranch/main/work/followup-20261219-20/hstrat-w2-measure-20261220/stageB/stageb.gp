\\ Stage B: norm poly (deg 336) factorpadic at p=7, no nfinit in this stage.
\\ Env: BLK=name PREC=precision. Input poly7_<BLK>_w2.gp (030333: w0).
\\ Method follows repo e48/deg7/ram7c.py (validated there on 003333/030333),
\\ reimplemented in gp directly (no cypari2 on this PC).
\\ Improvement vs ram7c.py: do NOT reduce coefficients mod p^(prec+50).
\\ Cluster roots have valuation 3 after transform, so low coefficients have
\\ valuation up to 588; naive reduction creates a spurious x^171 factor
\\ (observed 2026-12-20 pilot, prec=30). factorpadic gets the exact Nt.
\\ Nt is cached to nt_<BLK>.gp (norm computation ~54s for 012333).
default(parisize, "12G");
blk = getenv("BLK"); prec = eval(getenv("PREC")); p = 7;
w = if(blk == "030333", "w0", "w2");
fn = Str("poly7_", blk, "_", w, ".gp");
ntfn = Str("nt_", blk, ".gp");
t0 = gettime();
if(#externstr(Str("test -f ", ntfn, " && echo 1")), Nt = eval(concat(readstr(ntfn))); d = poldegree(Nt); print(blk, " Nt from cache deg=", d, " ", gettime(), "ms"), f = eval(concat(readstr(fn))); print(blk, " deg f=", poldegree(f), " read ", gettime(), "ms"); fc = conj(f); N = simplify(f*fc/gcd(f, fc)); N = N*denominator(content(N)); N = N/content(N); d = poldegree(N); print(blk, " deg N=", d, " norm ", gettime(), "ms"); c = -1; for(cc = 0, 49, if(valuation(subst(N, x, cc), p) == 0, c = cc; break)); print(blk, " c=", c); Nt = simplify(x^d * subst(N, x, c + 1/x)); Nt = Nt*denominator(content(Nt)); Nt = Nt/content(Nt); write(ntfn, Nt); print(blk, " deg Nt=", poldegree(Nt), " v(lc)=", valuation(polcoef(Nt, d), p), " transform+cache ", gettime(), "ms"));
t1 = gettime();
fp = factorpadic(Nt, p, prec);
print(blk, " factorpadic prec=", prec, " time ", gettime(), "ms");
degs = vector(matsize(fp)[1], i, poldegree(fp[i,1]) * fp[i,2]);
print(blk, " factor degrees (with exp)=", vecsort(degs), " sum=", vecsum(degs));
for(i = 1, matsize(fp)[1], h = fp[i,1]; dh = poldegree(h); print(blk, "  factor deg=", dh, " exp=", fp[i,2], " v(const)=", valuation(polcoef(h,0), p), " rootval=", valuation(polcoef(h,0), p)/dh); write(Str("fac_", blk, "_", prec, "_", i, ".gp"), h));
print(blk, " total ", gettime(), "ms");
quit;
