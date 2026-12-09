# 軽い7進判定(ずらし＋ニュートン多角形の繰り返し、Montes の簡易版)
# 係数は Z[i](7 は Z[i] で惰性なので v(a+bi)=min(v(a),v(b)))。
# 分数の傾きが出たら、そのかたまりの根は Q_7^ur 上で分岐(確定)。
# 単根の1次因子(F_49)/重複なしの高次因子は不分岐。重複する高次因子は未決。
import sys, cypari2
from fractions import Fraction as Fr
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
p = int(sys.argv[2]); P0 = pari(open(sys.argv[1]).read())
mode = sys.argv[3] if len(sys.argv) > 3 else 'N'
x = pari('x')
if mode == 'N':  # Q 上の多項式 N=P*conj(P)/gcd
    Pc = pari(str(P0).replace('I', '(-I)'))
    f = pari.simplify(P0*Pc/pari.gcd(P0, Pc))
else:            # Q(i) 上の P そのまま
    f = P0
f = f*pari.denominator(pari.content(f))

def val(c):
    if c == 0: return None
    re, im = pari.real(c), pari.imag(c)
    vs = [int(pari.valuation(z, p)) for z in (re, im) if z != 0]
    return min(vs)

def coeffs(g):
    d = int(pari.poldegree(g)); return [g.polcoef(k) for k in range(d+1)]

def lower_hull(pts):
    pts = sorted(pts); h = []
    for q in pts:
        while len(h) >= 2:
            (x1, y1), (x2, y2) = h[-2], h[-1]
            if (y2-y1)*(q[0]-x1) >= (q[1]-y1)*(x2-x1): h.pop()
            else: break
        h.append(q)
    return h

res = {'unram': 0, 'ram': 0, 'open': 0}
log = []
def explore(g, lo, depth, tag):
    # g の根のうち v>lo のものを調べる(lo は整数か None=-inf)
    cs = coeffs(g); d = len(cs)-1
    pts = [(k, val(c)) for k, c in enumerate(cs) if c != 0]
    h = lower_hull(pts)
    segs = []
    for (x1, y1), (x2, y2) in zip(h, h[1:]):
        s = Fr(y1-y2, x2-x1)   # 根の付値
        segs.append((s, x1, x2))
    # x=0 側に根0があれば(定数項0)無視(起きない想定)
    for s, x1, x2 in segs:
        m = x2-x1
        if lo is not None and s <= lo: continue
        if s.denominator != 1:
            res['ram'] += m; log.append((tag, 'ram', str(s), m)); continue
        sv = int(s)
        # g(7^sv y) の残差多項式
        gg = pari.subst(g, 'x', pari(p)**sv*x)
        cc = coeffs(gg); mv = min(val(c) for c in cc if c != 0)
        terms = []
        for k in range(x1, x2+1):
            c = cc[k]
            if c != 0 and val(c) == mv:
                c2 = c/pari(p)**mv
                a = int(pari.real(c2) % p) if pari.real(c2) != 0 else 0
                b = int(pari.imag(c2) % p) if pari.imag(c2) != 0 else 0
                terms.append(f'({a}+{b}*t)*x^{k-x1}')
        r = pari(f'factormod({"+".join(terms)},[t^2+1,{p}])')
        for j in range(int(pari.matsize(r)[0])):
            phi = r[0][j]; mu = int(r[1][j]); dphi = int(pari.poldegree(phi))
            if mu == 1:
                res['unram'] += dphi; log.append((tag, 'unram', sv, dphi)); continue
            if dphi > 1 or depth > 40:
                res['open'] += dphi*mu; log.append((tag, 'open', sv, dphi, mu)); continue
            c0 = pari.lift(pari.lift(-phi.polcoef(0)))  # 多項式 in t
            a = int(c0.polcoef(0)); b = int(c0.polcoef(1)) if pari.poldegree(c0) >= 1 else 0
            rt = pari(a) + pari(b)*pari('I')
            # 根 = 7^sv (rt + y')、 v(y')>0 → g2(z)=g(7^sv*rt + z)、z の付値 > sv
            g2 = pari.subst(g, 'x', pari(p)**sv*rt + x)
            explore(g2, sv, depth+1, tag+f'/{sv}:{a}+{b}i')
explore(f, None, 0, '')
print(sys.argv[1], 'deg', int(pari.poldegree(f)), res, flush=True)
for l in log: print(l)
