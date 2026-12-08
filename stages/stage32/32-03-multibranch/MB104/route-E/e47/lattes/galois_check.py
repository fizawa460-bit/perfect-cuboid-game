"""Numerical sanity check of Lemma C (odd leg): Lambda = gamma Z[i], n = N(gamma) odd.
sigma = [s,K] with s_2 = 1, s_p = -1 (p odd) fixes H_4 = Q(zeta_8) and sends P_z -> P_{z'} (up to Aut),
z' = z on the 2-part, -z on the odd part.  Lemma: v_z in H_4  =>  odd part of z is 0  (=> <= 2 values).
Check: u(z') == u(z) (equivalently u(z') == u(i^k z) for some k)  iff  gamma | w  (z = w/4)."""
import mpmath as mp
from lattes_lib import *
def gauss_mod(w, g):
    # reduce gaussian int w modulo gaussian int g (nearest)
    q = w / g; q = complex(round(q.real), round(q.imag)); return w - g*q
bad = 0; tot = 0
for n in range(1, 60, 2):
    for L in sorted(set(canon_unit(L) for L in hnf_lattices(n))):
        A, B, D = L
        # is L an ideal (f=1)?  L ideal iff i*L == L
        if hnf_of(complex(0, A), complex(-D, B)) != L: continue
        lg = Leg(L)
        # gamma: generator; L = gamma Z[i]; find gamma of norm n in L
        gam = None
        for x in range(-n, n+1):
            for y in range(-n, n+1):
                if x*x+y*y == n and hnf_of(complex(x, y), complex(-y, x)) == L: gam = complex(x, y); break
            if gam: break
        inv4 = pow(4, -1, n) if n > 1 else 0
        with mp.workdps(lg.dps):
            cnt0 = 0
            for rx in range(2*A):
                for ry in range(2*D):
                    w = complex(1+2*rx, 1+2*ry)
                    k = complex((-2*w.real*inv4) % n, (-2*w.imag*inv4) % n)
                    w2 = w + 4*k
                    z = mp.mpc(w.real, w.imag)/4; z2 = mp.mpc(w2.real, w2.imag)/4
                    uz = lg.u_zeta(z/lg.w1)
                    same = any(abs(lg.u_zeta(mp.mpc(0,1)**j*z2/lg.w1) - uz) < mp.mpf(10)**(-lg.dps+20)*(1+abs(uz)) for j in range(4))
                    odd0 = abs(gauss_mod(w, gam)) < 1e-9 if n > 1 else True
                    tot += 1
                    if same != odd0: bad += 1
                    cnt0 += odd0
        print(f"n={n} L={L} gamma={gam}: points z (mod L, 4n of them) with odd part 0: {cnt0}", flush=True)
print("total z checked", tot, "lemma violations", bad)
