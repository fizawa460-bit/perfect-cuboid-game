"""Guaranteed area per P anchor inside its own 4 triangles: u*(s) = min over link patterns (see sub-breakdown2 sec.2)."""
import math, tri
pi = math.pi
L = tri.L; sig = math.sqrt(1 + (pi / L) ** 2); c = 1 / sig; r1 = math.asinh(c)
def ustar(s, n=300):
    U1 = tri.Uk(s, 1, n, n); U2 = tri.Uk(s, 2, n, n); U3 = tri.Uk(s, 3, n, n)
    pats = {'0': 4 * U1, '1': 2 * U1 + U2, '2adj': U1 + U2 + U3 / 3, '2opp': 2 * U2, 'clu3': U1 / 2 + U2 + U3 / 2}
    return min(pats.values()), pats
if __name__ == '__main__':
    q = math.cosh(L / 2) - 1
    print("old: u=%.5f F=%.5f" % (pi * q, (1 - q) * math.exp(c * (L / 2 - r1))))
    for s in [0.7643, 0.85, 0.95, 1.05, 1.15, 1.25, 1.35, 1.45, 1.55, 1.65, 1.8]:
        u, p = ustar(s, 200)
        print("s=%.4f u*=%.5f F=%.5f  " % (s, u, (1 - u / pi) * math.exp(c * (s - r1))) + " ".join("%s %.4f" % kv for kv in p.items()), flush=True)
