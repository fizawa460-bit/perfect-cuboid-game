r"""Sanity check of the collar lemma m >= M(D) (collar2.py) on explicit orbifolds H^2/<half-turns at the vertices of a
regular m-gon> (a disc with m cone points of angle pi and one funnel).  [numerical; not part of the proof]
D = min over cone points and over lifts h(axis g), g = R_1 R_2 ... R_m (the boundary class), approximated by words of
length <= W.  Constraints of the lemma checked on short words: cone distance >= l, translation lengths >= l0."""
import math, itertools
import collar2 as C2
def mink(x, y): return -x[0]*y[0] + x[1]*y[1] + x[2]*y[2]
def pt(r, th): return (math.cosh(r), math.sinh(r)*math.cos(th), math.sinh(r)*math.sin(th))
def halfturn(p):
    # x -> -x - 2<x,p> p  as a matrix acting on column vectors
    J = [-1, 1, 1]
    return [[-(1 if i == j else 0) - 2 * p[i] * J[j] * p[j] for j in range(3)] for i in range(3)]
def mul(A, B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def app(A, x): return tuple(sum(A[i][k]*x[k] for k in range(3)) for i in range(3))
def tr(A): return A[0][0] + A[1][1] + A[2][2]
def transl(A):
    t = (tr(A) - 1) / 2; return math.acosh(t) if t >= 1 else 0.0
def axis_normal(A):
    # eigenvectors for e^{+-l}: solve (A - lam I) v = 0 via cross products of rows
    l = transl(A); out = []
    for lam in (math.exp(l), math.exp(-l)):
        M = [[A[i][j] - (lam if i == j else 0) for j in range(3)] for i in range(3)]
        r0, r1 = M[0], M[1]
        v = (r0[1]*r1[2]-r0[2]*r1[1], r0[2]*r1[0]-r0[0]*r1[2], r0[0]*r1[1]-r0[1]*r1[0])
        if max(abs(c) for c in v) < 1e-12: r1 = M[2]; v = (r0[1]*r1[2]-r0[2]*r1[1], r0[2]*r1[0]-r0[0]*r1[2], r0[0]*r1[1]-r0[1]*r1[0])
        out.append(v)
    n1, n2 = out
    # Minkowski normal s with <s,n1>=<s,n2>=0: s = J (n1 x n2)
    c = (n1[1]*n2[2]-n1[2]*n2[1], n1[2]*n2[0]-n1[0]*n2[2], n1[0]*n2[1]-n1[1]*n2[0])
    s = (-c[0], c[1], c[2]); nn = math.sqrt(abs(mink(s, s))); return tuple(x / nn for x in s)
def dist_pt_line(p, s): return math.asinh(abs(mink(p, s)))
def dist(p, q): return math.acosh(max(1.0, -mink(p, q)))
def check(m, rad, W=5):
    P = [pt(rad, 2*math.pi*k/m) for k in range(m)]; R = [halfturn(p) for p in P]
    g = R[0]
    for k in range(1, m): g = mul(g, R[k])
    lg = transl(g)
    if tr(g) < 3.01: return 0.0, 0.0, 0.0, 0.0
    s = axis_normal(g)
    # words (no immediate repeats) up to length W: images of the axis normal and of cone points
    words = [([], [[1,0,0],[0,1,0],[0,0,1]])]; frontier = words[:]
    for _ in range(W):
        nf = []
        for w, A in frontier:
            for k in range(m):
                if w and w[-1] == k: continue
                nf.append((w + [k], mul(A, R[k])))
        words += nf; frontier = nf
    D = min(dist_pt_line(P[0], app(A, s)) for _, A in words)
    syst = min([transl(A) for w, A in words if len(w) % 2 == 0 and len(w) > 0 and tr(A) > 3.0000001] + [99])
    cone = min(dist(P[0], app(A, P[k])) for w, A in words for k in range(m) if not (len(w) == 0 and k == 0) and dist(P[0], app(A, P[k])) > 1e-9)
    return lg, D, syst, cone
if __name__ == '__main__':
  for m in range(3, 11):
      rad = 0.3
      while True:
          lg, D, syst, cone = check(m, rad, W=3)
          if syst >= C2.L0 - 1e-9 and cone >= C2.L - 1e-9 and lg >= C2.L0: break
          rad += 0.02
      lg, D, syst, cone = check(m, rad, W=6 if m <= 5 else 4)
      Mb = math.exp(C2.log_mlow(D))
      print("m=%2d radius %.2f: boundary %.3f, systole(short words) %.3f, min cone dist %.3f, D=%.3f -> lemma lower bound M(D)=%.2f %s"
            % (m, rad, lg, syst, cone, D, Mb, "OK" if Mb <= m + 1e-9 else "VIOLATED"))
