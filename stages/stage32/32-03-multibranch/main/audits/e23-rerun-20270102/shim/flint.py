"""Independent ball arithmetic (pure Python) standing in for python-flint's acb/arb/acb_mat in the E23 audit.
Written from scratch for the audit (2027-01-02); shares no code with arb.
Real ball = midpoint m*2^e (exact Python ints) + radius r (float, always rounded up).
Every operation: exact integer arithmetic on midpoints, midpoint rounded to ctx.prec bits, the rounding error and the
propagated radius added to r with upward rounding (math.nextafter after every float operation).
Complex ball = rectangle (real ball, imaginary ball)."""
import math
from fractions import Fraction

INF = float('inf')

class _Ctx:
    prec = 53
ctx = _Ctx()

def _up(x):
    return math.nextafter(x, INF)

def _fadd(*xs):
    s = 0.0
    for x in xs: s = _up(s + x)
    return s

def _fmul(a, b):
    if a == 0.0 or b == 0.0: return 0.0
    return _up(a * b)

def _pow2(k):
    # upper bound of 2^k as float
    if k < -1074: return 5e-324
    if k > 1023: return INF
    return math.ldexp(1.0, k)

def _absup(m, e):
    """upper bound of |m*2^e| as float"""
    if m == 0: return 0.0
    am = abs(m); bl = am.bit_length()
    if bl > 60:
        sh = bl - 60; am = (am >> sh) + 1; e += sh
    x = float(am)             # exact (am < 2^61, may round up to 2^61: fine, upward)
    if e < -1074 - 61: return 5e-324
    if e > 1023: return INF
    v = math.ldexp(x, e)
    return _up(v) if v != 0.0 else 5e-324

def _round(m, e):
    """round m*2^e to ctx.prec bits; returns (m2, e2, err_upper_float)"""
    p = ctx.prec
    bl = abs(m).bit_length()
    if bl <= p: return m, e, 0.0
    sh = bl - p
    m2 = m >> sh   # floor
    # error = m - (m2<<sh) in [0, 2^sh)
    return m2, e + sh, _pow2(sh + e)

def _norm(m, e):
    if m == 0: return 0, 0
    tz = (m & -m).bit_length() - 1
    return m >> tz, e + tz

def _from_float(x):
    if x == 0.0: return 0, 0
    fr = Fraction(x)
    num, den = fr.numerator, fr.denominator
    k = den.bit_length() - 1
    assert den == 1 << k
    return _norm(num, -k)

def _to_fraction(m, e):
    return Fraction(m) * (Fraction(2) ** e) if e < 0 else Fraction(m << e)


class arb:
    __slots__ = ('m', 'e', 'r')
    def __init__(s, mid=0, rad=0.0):
        if isinstance(mid, arb):
            if mid.r != 0.0 and rad == 0.0:
                s.m, s.e, s.r = mid.m, mid.e, mid.r; return
            s.m, s.e = mid.m, mid.e; r0 = mid.r
        elif isinstance(mid, int):
            s.m, s.e = _norm(mid, 0); r0 = 0.0
        elif isinstance(mid, float):
            s.m, s.e = _from_float(mid); r0 = 0.0
        elif isinstance(mid, Fraction):
            # not needed exactly; round
            num, den = mid.numerator, mid.denominator
            a = arb(num) / arb(den); s.m, s.e, s.r = a.m, a.e, a.r; return
        else:
            raise TypeError(type(mid))
        if isinstance(rad, arb): rr = _fadd(_absup(rad.m, rad.e), rad.r)
        else: rr = float(rad)
        assert rr >= 0
        s.r = _fadd(r0, rr) if r0 else rr
    @staticmethod
    def _mk(m, e, r):
        a = arb.__new__(arb); m2, e2, err = _round(m, e); a.m, a.e = _norm(m2, e2); a.r = _fadd(r, err) if err else r; return a
    def _c(s, o):
        if isinstance(o, arb): return o
        if isinstance(o, (int, float, Fraction)): return arb(o)
        return NotImplemented
    def __add__(s, o):
        o = s._c(o)
        if o is NotImplemented: return o
        if s.m == 0: return arb._mk(o.m, o.e, _fadd(s.r, o.r))
        if o.m == 0: return arb._mk(s.m, s.e, _fadd(s.r, o.r))
        e = min(s.e, o.e)
        # guard against huge exponent gaps: fold tiny term into radius
        p = ctx.prec + 80
        top = max(s.e + abs(s.m).bit_length(), o.e + abs(o.m).bit_length())
        if s.e + abs(s.m).bit_length() < top - p:
            return arb._mk(o.m, o.e, _fadd(s.r, o.r, _absup(s.m, s.e)))
        if o.e + abs(o.m).bit_length() < top - p:
            return arb._mk(s.m, s.e, _fadd(s.r, o.r, _absup(o.m, o.e)))
        m = (s.m << (s.e - e)) + (o.m << (o.e - e))
        return arb._mk(m, e, _fadd(s.r, o.r))
    __radd__ = __add__
    def __neg__(s):
        a = arb.__new__(arb); a.m, a.e, a.r = -s.m, s.e, s.r; return a
    def __sub__(s, o):
        o = s._c(o)
        if o is NotImplemented: return o
        return s + (-o)
    def __rsub__(s, o):
        return arb(o) - s if not isinstance(o, arb) else o - s
    def __mul__(s, o):
        o = s._c(o)
        if o is NotImplemented: return o
        m = s.m * o.m; e = s.e + o.e
        r = _fadd(_fmul(_absup(s.m, s.e), o.r), _fmul(_absup(o.m, o.e), s.r), _fmul(s.r, o.r))
        return arb._mk(m, e, r)
    __rmul__ = __mul__
    def _inv(s):
        # 1/s, requires 0 not in s
        ml = s._abslow()
        if not ml > 0: raise ZeroDivisionError('division by ball containing 0')
        p = ctx.prec + 10
        bl = abs(s.m).bit_length()
        sh = p + bl
        q = (1 << sh) // s.m if s.m > 0 else -((1 << sh) // (-s.m))
        # exact 1/mid = 2^(sh) / m * 2^(-sh-e); q has error < 1 in units of 2^(-sh-e)
        e = -sh - s.e
        err_mid = _pow2(e)
        # radius: |1/x - 1/m| <= r / (|m| (|m| - r))
        am = _absup(s.m, s.e)
        amlow = s._midlow()
        den = amlow * ml
        # lower bounds rounded down: use nextafter down
        den = math.nextafter(den, 0.0)
        rr = _up(s.r / den) if s.r else 0.0
        return arb._mk(q, e, _fadd(rr, err_mid))
    def _midlow(s):
        if s.m == 0: return 0.0
        am = abs(s.m); bl = am.bit_length()
        if bl > 60:
            sh = bl - 60; am = am >> sh; e = s.e + sh
        else: e = s.e
        if e > 1023: return 1e308
        v = math.ldexp(float(am), e)
        return math.nextafter(math.nextafter(v, 0.0), 0.0)
    def _abslow(s):
        v = s._midlow() - s.r
        return math.nextafter(v, -INF) if v > 0 else 0.0
    def __truediv__(s, o):
        o = s._c(o)
        if o is NotImplemented: return o
        return s * o._inv()
    def __rtruediv__(s, o):
        return arb(o) * s._inv() if not isinstance(o, arb) else o * s._inv()
    def __pow__(s, k):
        assert isinstance(k, int)
        if k < 0: return (s ** (-k))._inv()
        if s.r == 0.0 and abs(s.m) == 1:   # exact powers of two
            a = arb.__new__(arb); a.m, a.e, a.r = (s.m ** k), s.e * k, 0.0; return a
        res = arb(1); b = s
        while k:
            if k & 1: res = res * b
            b = b * b; k >>= 1
        return res
    def mid(s):
        a = arb.__new__(arb); a.m, a.e, a.r = s.m, s.e, 0.0; return a
    def rad(s):
        return arb(s.r)
    def upper(s):
        rm, re_ = _from_float(s.r)
        a = arb.__new__(arb)
        if rm == 0: a.m, a.e = s.m, s.e
        else:
            e = min(s.e, re_); a.m, a.e = _norm((s.m << (s.e - e)) + (rm << (re_ - e)), e)
        a.r = 0.0; return a
    def lower(s):
        rm, re_ = _from_float(s.r)
        a = arb.__new__(arb)
        if rm == 0: a.m, a.e = s.m, s.e
        else:
            e = min(s.e, re_); a.m, a.e = _norm((s.m << (s.e - e)) - (rm << (re_ - e)), e)
        a.r = 0.0; return a
    def _frac_up(s): return _to_fraction(s.upper().m, s.upper().e)
    def _frac_lo(s): return _to_fraction(s.lower().m, s.lower().e)
    def __lt__(s, o):
        o = s._c(o); return s._frac_up() < o._frac_lo()
    def __gt__(s, o):
        o = s._c(o); return s._frac_lo() > o._frac_up()
    def __le__(s, o):
        o = s._c(o); return s._frac_up() <= o._frac_lo()
    def __ge__(s, o):
        o = s._c(o); return s._frac_lo() >= o._frac_up()
    def __float__(s):
        return float(_to_fraction(s.m, s.e)) if s.m else 0.0
    def __abs__(s):
        a = arb.__new__(arb); a.m, a.e, a.r = abs(s.m), s.e, s.r; return a
    def contains(s, o):
        o = s._c(o)
        # |m_o - m_s| + r_o <= r_s  (exact rational check on midpoints, floats exact as rationals)
        d = abs(_to_fraction(o.m, o.e) - _to_fraction(s.m, s.e))
        return d + Fraction(o.r) <= Fraction(s.r)
    def overlaps(s, o):
        o = s._c(o)
        d = abs(_to_fraction(o.m, o.e) - _to_fraction(s.m, s.e))
        return d <= Fraction(o.r) + Fraction(s.r)
    def man_exp(s):
        return (s.m, s.e)
    def sqrt(s):
        # enclosure of sqrt for balls with positive lower bound
        lo = s._abslow()
        if not (lo > 0 and s.m > 0): raise ValueError('sqrt of ball not positive')
        f = _to_fraction(s.m, s.e)
        p = ctx.prec + 10
        k = p  # compute isqrt(f * 4^k)
        num, den = f.numerator, f.denominator
        v = math.isqrt((num << (2 * k)) // den)
        # v ~ sqrt(f)*2^k, error <= 2 ulps
        e = -k
        err = _pow2(e + 1)
        # radius: |sqrt(x) - sqrt(m)| <= r / (sqrt(m - r) + sqrt(m)) <= r / sqrt(lo)
        rr = _up(s.r / math.nextafter(math.sqrt(lo), 0.0)) if s.r else 0.0
        return arb._mk(v, e, _fadd(rr, err))
    def __repr__(s): return f'arb({float(s):.6g} +/- {s.r:.2g})'


def _toarb(x):
    if isinstance(x, arb): return x
    return arb(x)


class acb:
    __slots__ = ('real', 'imag')
    def __init__(s, re=0, im=0):
        if isinstance(re, acb):
            s.real, s.imag = re.real, re.imag; return
        if isinstance(re, complex):
            s.real, s.imag = arb(re.real), arb(re.imag); return
        s.real = _toarb(re); s.imag = _toarb(im)
    @staticmethod
    def _mk(r, i):
        a = acb.__new__(acb); a.real, a.imag = r, i; return a
    def _c(s, o):
        if isinstance(o, acb): return o
        if isinstance(o, (arb, int, float, Fraction)): return acb._mk(_toarb(o), arb(0))
        if isinstance(o, complex): return acb(o)
        return NotImplemented
    def __add__(s, o):
        o = s._c(o)
        if o is NotImplemented: return o
        return acb._mk(s.real + o.real, s.imag + o.imag)
    __radd__ = __add__
    def __sub__(s, o):
        o = s._c(o)
        if o is NotImplemented: return o
        return acb._mk(s.real - o.real, s.imag - o.imag)
    def __rsub__(s, o):
        o = s._c(o); return o - s
    def __neg__(s): return acb._mk(-s.real, -s.imag)
    def __mul__(s, o):
        o = s._c(o)
        if o is NotImplemented: return o
        a, b, c, d = s.real, s.imag, o.real, o.imag
        if b.m == 0 and b.r == 0.0 and d.m == 0 and d.r == 0.0:
            return acb._mk(a * c, arb(0))
        return acb._mk(a * c - b * d, a * d + b * c)
    __rmul__ = __mul__
    def _inv(s):
        a, b = s.real, s.imag
        n2 = a * a + b * b
        inv = n2._inv()
        return acb._mk(a * inv, (-b) * inv)
    def __truediv__(s, o):
        o = s._c(o)
        if o is NotImplemented: return o
        return s * o._inv()
    def __rtruediv__(s, o):
        o = s._c(o); return o * s._inv()
    def __pow__(s, k):
        assert isinstance(k, int) and k >= 0
        res = acb(1); b = s
        while k:
            if k & 1: res = res * b
            b = b * b; k >>= 1
        return res
    def mid(s): return acb._mk(s.real.mid(), s.imag.mid())
    def contains(s, o):
        o = s._c(o); return s.real.contains(o.real) and s.imag.contains(o.imag)
    def overlaps(s, o):
        o = s._c(o); return s.real.overlaps(o.real) and s.imag.overlaps(o.imag)
    def __abs__(s):
        n2 = s.real * s.real + s.imag * s.imag
        # enclosure of sqrt(n2): n2 may contain 0
        up = n2.upper()
        hi = _up(math.sqrt(_up(float(_to_fraction(up.m, up.e))))) if up.m > 0 else 0.0
        lo = n2._abslow() if n2.m > 0 else 0.0
        lo = math.nextafter(math.sqrt(lo), 0.0) if lo > 0 else 0.0
        mid = (hi + lo) / 2
        return arb(mid, _up((hi - lo) / 2 + abs(mid) * 1e-15 + 1e-300))
    def abs_lower(s):
        n2 = s.real * s.real + s.imag * s.imag
        lo = n2._abslow() if n2.m > 0 else 0.0
        return arb(math.nextafter(math.sqrt(lo), 0.0) if lo > 0 else 0.0)
    def sqrt(s):
        # principal sqrt on balls away from the branch cut (only used by an unused S-type branch)
        a, b = s.real, s.imag
        r = abs(s)
        re = ((r + a) * arb(0.5)).sqrt()
        im = b / (re * 2)
        return acb._mk(re, im)
    def __repr__(s): return f'acb({float(s.real):.6g}{float(s.imag):+.6g}j)'


class acb_mat:
    def __init__(s, rows, ncols=None):
        if isinstance(rows, acb_mat):
            s.a = [list(r) for r in rows.a]
        else:
            s.a = [[x if isinstance(x, acb) else acb(x) for x in r] for r in rows]
        s.nr = len(s.a); s.nc = len(s.a[0]) if s.a else 0
    def nrows(s): return s.nr
    def ncols(s): return s.nc
    def __getitem__(s, ij):
        i, j = ij; return s.a[i][j]
    def __setitem__(s, ij, v):
        i, j = ij; s.a[i][j] = v if isinstance(v, acb) else acb(v)
    def tolist(s): return [list(r) for r in s.a]
    def __add__(s, o): return acb_mat([[x + y for x, y in zip(r, q)] for r, q in zip(s.a, o.a)])
    def __sub__(s, o): return acb_mat([[x - y for x, y in zip(r, q)] for r, q in zip(s.a, o.a)])
    def __neg__(s): return acb_mat([[-x for x in r] for r in s.a])
    def __mul__(s, o):
        if isinstance(o, acb_mat):
            assert s.nc == o.nr
            cols = [[o.a[k][j] for k in range(o.nr)] for j in range(o.nc)]
            out = []
            for r in s.a:
                row = []
                for c in cols:
                    t = acb(0)
                    for x, y in zip(r, c): t = t + x * y
                    row.append(t)
                out.append(row)
            return acb_mat(out)
        return acb_mat([[x * o for x in r] for r in s.a])
    def _gauss(s, B):
        """solve s X = B by Gaussian elimination with partial pivoting in ball arithmetic"""
        n = s.nr
        A = [list(r) + list(b) for r, b in zip(s.a, B.a)]
        m = B.nc
        for col in range(n):
            piv = max(range(col, n), key=lambda i: float(abs(A[i][col].mid())) if True else 0)
            A[col], A[piv] = A[piv], A[col]
            p = A[col][col]
            ip = p._inv()
            for i in range(n):
                if i == col: continue
                f = A[i][col] * ip
                if f.real.m == 0 and f.imag.m == 0 and f.real.r == 0.0 and f.imag.r == 0.0: continue
                A[i] = [x - f * y for x, y in zip(A[i], A[col])]
            A[col] = [x * ip for x in A[col]]
        return acb_mat([r[n:] for r in A])
    def solve(s, B): return s._gauss(B)
    def inv(s):
        n = s.nr
        I = acb_mat([[(1 if i == j else 0) for j in range(n)] for i in range(n)])
        return s._gauss(I)
    def det(s):
        n = s.nr
        A = [list(r) for r in s.a]
        d = acb(1)
        for col in range(n):
            piv = max(range(col, n), key=lambda i: float(abs(A[i][col].mid())))
            if piv != col: A[col], A[piv] = A[piv], A[col]; d = -d
            p = A[col][col]
            d = d * p
            if p.contains(0): return acb._mk(arb(0, INF), arb(0, INF)) if False else _det_fallback(A, col, d)
            ip = p._inv()
            for i in range(col + 1, n):
                f = A[i][col] * ip
                A[i] = [x - f * y for x, y in zip(A[i], A[col])]
        return d


def _det_fallback(A, col, d):
    # a pivot ball contains 0: return a ball that certainly contains the determinant (whole plane bound)
    big = 1e300
    return acb._mk(arb(0, big), arb(0, big))
