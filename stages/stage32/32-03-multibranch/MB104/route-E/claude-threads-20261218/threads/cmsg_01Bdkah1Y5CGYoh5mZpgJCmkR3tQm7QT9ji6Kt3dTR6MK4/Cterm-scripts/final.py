"""[sub-Cterm] final table: audited 10.98 chain + (a) C-centred |C| bound (t=2.00) and/or (b) eps0 = 0.235 (N3 via S^(4))."""
import math, json, kchainR as K
from multiprocessing import Pool
pi = math.pi
E = dict((round(t, 2), e) for t, e in json.load(open('etab.json')))
def job(arg):
    lab, row, C, eps, t = arg
    kw = dict(eps0=eps, row=K.ROWS[row])
    if C: e = E[t]; kw.update(Cdist=t, eC=e, fLC=(pi / 3) / e)
    b, inf = K.run(**kw); return lab, row, b, inf
if __name__ == '__main__':
    jobs = []
    for row in ("C''", "K_near", "C'", "cone6"):
        jobs += [("audited", row, False, 0.13, None), ("|C| C-centred t=2.00", row, True, 0.13, 2.0),
                 ("eps0=0.235", row, False, 0.235, None), ("both (t=2.00)", row, True, 0.235, 2.0),
                 ("both (t=1.96)", row, True, 0.235, 1.96), ("eps0=0.2 + |C|", row, True, 0.2, 2.0)]
    with Pool(4) as p: res = p.map(job, jobs)
    for lab, row, b, inf in res:
        print("%-22s %-7s %.4f  T*=%.3f La=%.3f rf=%.3f tcA=%.3f" % (lab, row, b, *inf))
