\\ Residual polynomial of P(u)/7^588 mod 7 for 012333 (and general BLK).
default(parisize, "4G");
blk = getenv("BLK"); p = 7;
Nt = eval(concat(readstr(Str("nt_", blk, ".gp")))); d = poldegree(Nt);
vk = vector(d+1, i, valuation(polcoef(Nt, d-(i-1)), p) + 3*(d-(i-1)));
vmin = vecmin(vk);
print(blk, " vmin=", vmin);
for(k = 0, d, if(vk[k+1] <= vmin + 2, print(blk, "  k=", k, " vk-vmin=", vk[k+1]-vmin, " coeffmod7=", lift(Mod(polcoef(Nt, d-k) * 343^(d-k) / p^vmin, p)))));
quit;
