"""[sub-Cterm] chain with the C-centred |C| bound (Cdist=t, eC=e_cons(t), floor coef (pi/3)/eC), and with eps0 raised."""
import math, json, sys, kchainR as K
from multiprocessing import Pool
pi = math.pi
E = json.load(open('etab.json'))
def job(arg):
    t, e, eps, row = arg
    kw = dict(eps0=eps, row=K.ROWS[row])
    if t is not None: kw.update(Cdist=t, eC=e, fLC=(pi / 3) / e)
    b, inf = K.run(**kw); return (t, eps, row, b, inf)
if __name__ == '__main__':
    jobs = [(t, e, 0.13, "C''") for t, e in E[::2]] + [(None, None, 0.13, "C''")]
    with Pool(4) as p: res = p.map(job, jobs)
    for r in res: print("t=%s eps=%.3f %s  %.4f  T*=%.3f" % (r[0], r[1], r[2], r[3], r[4][0]))
