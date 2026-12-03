"""E35 R09: degree of K over Q(i) for single covers, by integer relations among 1, K, ..., K^d with Gaussian-integer
coefficients (real and imaginary parts as separate unknowns; Re and Im of the relation must both vanish).
usage: python3 -I r09_minpoly.py K.pkl... -- maxdeg idx..."""
import sys, pickle, mpmath as mp
mp.mp.dps = 2480
k = sys.argv.index('--'); R = {}
for f in sys.argv[1:k]: R.update(pickle.load(open(f, 'rb')))
maxdeg = int(sys.argv[k + 1]); idxs = [int(a) for a in sys.argv[k + 2:]]
for ix in idxs:
    t, re, im, r = R[ix]; K = mp.mpc(mp.mpf(re), mp.mpf(im)); pw = [K ** j for j in range(maxdeg + 1)]
    found = None
    for d in range(1, maxdeg + 1):
        # unknowns a_j + i b_j: Re = sum a_j Re(K^j) - b_j Im(K^j), Im = sum a_j Im(K^j) + b_j Re(K^j); combine with sqrt(2)
        s2 = mp.sqrt(2)
        v = [pw[j].real + s2 * pw[j].imag for j in range(d + 1)] + [-pw[j].imag + s2 * pw[j].real for j in range(d + 1)]
        rel = mp.pslq(v, maxcoeff=10 ** (2300 // (2 * d + 2)), maxsteps=10 ** 6)
        if rel:
            c = [mp.mpc(rel[j], rel[d + 1 + j]) for j in range(d + 1)]
            if abs(sum(c[j] * pw[j] for j in range(d + 1))) < mp.mpf(10) ** -2000: found = d; break
    print(ix, t, 'degree over Q(i):', found if found else '>%d' % maxdeg, flush=True)
