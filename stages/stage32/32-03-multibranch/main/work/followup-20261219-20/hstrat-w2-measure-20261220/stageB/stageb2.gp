\\ Stage B improved: P(u) = u^d * Nt(343/u) = 343^d * N(c + u/343), d=336.
\\ Cluster roots: u valuation 1/7. Unramified roots: u valuation 3.
\\ P has a common 7-power factor in its coefficients (N is primitive,
\\ not monic); divide it out, then reduce coefficients mod 7^(prec+50)
\\ BEFORE factorpadic. Safe for the cluster factor (Hensel separation,
\\ segment slopes 1/7 vs 3); the unramified part degenerates to a
\\ u-power in the reduced polynomial and must be ignored (its 70+70
\\ gate is checked in the exact run).
\\ Env: BLK, PREC. Requires nt_<BLK>.gp cache from stageb.gp.
default(parisize, "12G");
blk = getenv("BLK"); prec = eval(getenv("PREC")); p = 7;
ntfn = Str("nt_", blk, ".gp");
t0 = gettime();
Nt = eval(concat(readstr(ntfn))); d = poldegree(Nt);
print(blk, " Nt deg=", d, " read ", gettime(), "ms");
vk = vector(d+1, i, valuation(polcoef(Nt, d-(i-1)), p) + 3*(d-(i-1)));
vmin = vecmin(vk);
print(blk, " coeff valuation min=", vmin, " at k=", select(k -> vk[k+1] == vmin, [0..d]));
M = p^(prec+50);
P = sum(k = 0, d, lift(Mod(polcoef(Nt, d-k) * 343^(d-k) / p^vmin, M)) * x^k);
print(blk, " P reduced mod 7^", prec+50, " build ", gettime(), "ms");
fp = factorpadic(P, p, prec);
print(blk, " factorpadic prec=", prec, " time ", gettime(), "ms");
print(blk, " nfac=", matsize(fp)[1]);
for(i = 1, matsize(fp)[1], h = fp[i,1]; dh = poldegree(h); vc = if(polcoef(h,0) == 0, -1, valuation(polcoef(h,0), p)); print(blk, "  factor deg=", dh, " exp=", fp[i,2], " v(const)=", vc); write(Str("fac2_", blk, "_", prec, "_", i, ".gp"), h));
quit;
