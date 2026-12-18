"""[sub-Cterm] ceilings: (i) any C-centred local area method (dense pattern: e <= 2pi/3 and e <= pi(cosh t - 2))
-> best case e=2pi/3 at t=1.622;  (ii) |C| -> 0;  with eps0 0.13 and 0.235."""
import math, kchainR as K
from multiprocessing import Pool
pi = math.pi; t0 = math.acosh(2 + 2 / 3)
def job(a):
    lab, kw = a; return lab, K.run(**kw)
J = [("local ceiling eps .13", dict(Cdist=t0, eC=2 * pi / 3, fLC=0.5)),
     ("local ceiling eps .235", dict(Cdist=t0, eC=2 * pi / 3, fLC=0.5, eps0=0.235)),
     ("|C|->0 eps .13", dict(Cterm=0.0)), ("|C|->0 eps .235", dict(Cterm=0.0, eps0=0.235))]
if __name__ == '__main__':
    print("t0 = %.4f, ratio e^{ct}/e = %.4f" % (t0, math.exp(K.C0 * t0) / (2 * pi / 3)))
    with Pool(4) as p:
        for lab, (b, inf) in p.map(job, J): print("%-24s %.4f T*=%.3f" % (lab, b, inf[0]))
