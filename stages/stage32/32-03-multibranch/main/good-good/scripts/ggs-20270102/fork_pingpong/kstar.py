#!/usr/bin/env python3
"""判定 K*（クライン結合）と十分条件 K0 の数値確認。

記号:
  S1 = z -> 1/z, S2 = z -> -z, S3 = z -> -1/z （SL2(C) の行列, 四元数の単位）
  b の行列 B = -(1/2) sum t_i S_i,  t_i = tr(S_i B),  sum t_i^2 = 4  (det B = 1)
  t = x + i y (x, y は実3次元)

確認すること:
  (1) cosh(2 D) = |t|^2 / 4,  D = d(o, 軸)  （o = j = V4 の固定点）
  (2) o から軸への最近点の方向 v は ±(x × y)/(|x||y|)  （軸の向き S1<->e1, S3<->e2, S2<->e3）
  (3) K0: max_i |(x×y)_i| < |y|^2  ならば K*（6点の凸包が 0 を含まない）
  (4) K* が成り立つ b では, V4 * Z/2 の既約な語（長さ 10 まで, ランダム多数）が単位元にならない
  (5) コンパクト（t 実）と場合(A)（ある t_i = 0）では K* が破れる
"""
import numpy as np, itertools, random, sys

I = 1j
S = {1: np.array([[0, I], [I, 0]]), 2: np.array([[I, 0], [0, -I]]), 3: np.array([[0, 1], [-1, 0]], dtype=complex)}
SIXPTS = [0, None, 1, -1, I, -I]  # None = 無限遠


def Bmat(t):
    return -0.5 * (t[0] * S[1] + t[1] * S[2] + t[2] * S[3])


def traces(B):
    return np.array([np.trace(S[k] @ B) for k in (1, 2, 3)])


def fixed_points(B):
    a, b, c, d = B[0, 0], B[0, 1], B[1, 0], B[1, 1]
    # c z^2 + (d - a) z - b = 0
    if abs(c) < 1e-300:
        return [None, -b / (d - a)]
    disc = np.sqrt((d - a) ** 2 + 4 * b * c + 0j)
    return [(-(d - a) + disc) / (2 * c), (-(d - a) - disc) / (2 * c)]


def sph(z):
    if z is None or abs(z) > 1e150:
        return np.array([0.0, 0.0, 1.0])
    r2 = abs(z) ** 2
    return np.array([2 * z.real, 2 * z.imag, r2 - 1]) / (r2 + 1)


def mob(z, X, Y):
    """M(z) = (z - X)/(z - Y),  M(inf) = 1"""
    if z is None:
        return 1.0 + 0j
    return (z - X) / (z - Y)


def zero_in_hull(pts, tol=0.0):
    """平面の有限点集合の凸包が 0 を含むか（0 を通る開いた半平面に全点が入らないか）。
    全点が開いた半平面に入る <=> 偏角をソートしたときの最大の隙間 > pi。"""
    angs = sorted(np.angle(p) for p in pts)
    gaps = [angs[k + 1] - angs[k] for k in range(len(angs) - 1)] + [angs[0] + 2 * np.pi - angs[-1]]
    return max(gaps) <= np.pi + tol, max(gaps)


def kstar(t):
    B = Bmat(t)
    X, Y = fixed_points(B)
    if X is None or Y is None:
        X, Y = Y, X
    if Y is None:  # M(z) = z - X 型に取り替える（Y = 無限遠）
        pts = [(p - X) if p is not None else None for p in SIXPTS]
        if any(p is None for p in pts):
            return False, None  # 無限遠が固定点 = 6点の1つと一致 -> 判定外（破れる側に数える）
        return (not zero_in_hull(pts)[0]), zero_in_hull(pts)[1]
    for p in SIXPTS:
        if p is not None and (abs(p - X) < 1e-14 or abs(p - Y) < 1e-14):
            return False, None
    pts = [mob(p, X, Y) for p in SIXPTS]
    inside, gap = zero_in_hull(pts)
    return (not inside), gap


def k0(t):
    x, y = t.real, t.imag
    c = np.cross(x, y)
    return np.max(np.abs(c)) < np.dot(y, y)


def random_t(scale=1.0, rng=np.random):
    """sum t_i^2 = 4 の上のランダムな点: x ⟂ y, |x|^2 - |y|^2 = 4"""
    y = rng.normal(size=3) * scale
    u = rng.normal(size=3)
    u -= np.dot(u, y) / max(np.dot(y, y), 1e-300) * y
    u /= np.linalg.norm(u)
    x = u * np.sqrt(4 + np.dot(y, y))
    return x + I * y


def dist_o(B):
    # SL2(C) の g について cosh d(j, g j) = ||g||_F^2 / 2
    return np.arccosh(max(1.0, np.linalg.norm(B) ** 2 / 2)) / 2  # d(o, bo) = 2D


def check():
    rng = np.random.default_rng(1)
    bad = 0
    # (1) (2)
    for _ in range(2000):
        t = random_t(rng.uniform(0.05, 20), rng)
        B = Bmat(t)
        assert abs(np.sum(t ** 2) - 4) < 1e-9
        assert np.allclose(B @ B, -np.eye(2), atol=1e-8 * (1 + abs(t).max() ** 2))
        assert np.allclose(traces(B), t, atol=1e-9 * (1 + abs(t).max()))
        D = dist_o(B)
        assert abs(np.cosh(2 * D) - np.sum(abs(t) ** 2) / 4) < 1e-7 * np.cosh(2 * D)
        X, Y = fixed_points(B)
        mid = sph(X) + sph(Y)
        if np.linalg.norm(mid) < 1e-6:
            continue
        mid /= np.linalg.norm(mid)
        x, y = t.real, t.imag
        v = np.cross(x, y) / (np.linalg.norm(x) * np.linalg.norm(y))
        # S1 <-> e1 (±1), S2 <-> e3 (0,∞), S3 <-> e2 (±i)
        v_axes = np.abs(np.array([v[0], v[2], v[1]]))
        if not np.allclose(np.abs(mid), v_axes, atol=1e-6):
            bad += 1
        # 角 ψ: cos ψ = tanh D
        cpsi = np.linalg.norm(sph(X) + sph(Y)) / 2
        assert abs(cpsi - np.tanh(D)) < 1e-6
    print("(1)(2) 距離と方向の式: 食い違い", bad, "/ 2000")
    # (3) K0 => K*
    n0 = ns = viol = 0
    for _ in range(200000):
        t = random_t(rng.uniform(0.05, 30), rng)
        a = k0(t)
        s, _g = kstar(t)
        n0 += a
        ns += s
        if a and not s:
            viol += 1
    print("(3) 20万点: K0 成立", n0, " K* 成立", ns, " K0 なのに K* でない", viol)
    # (5)
    fails = 0
    for _ in range(20000):
        x = rng.normal(size=3)
        x *= 2 / np.linalg.norm(x)
        if kstar(x.astype(complex))[0]:
            fails += 1
    for _ in range(20000):
        t = random_t(rng.uniform(0.05, 30), rng)
        i = rng.integers(3)
        # 場合(A): t_i = 0 の二次曲線の上の点
        j, k = [m for m in range(3) if m != i]
        w = rng.normal() + I * rng.normal()
        tt = np.zeros(3, complex)
        tt[j] = 2 * np.cos(w)
        tt[k] = 2 * np.sin(w)
        if kstar(tt)[0]:
            fails += 1
    print("(5) コンパクト2万・場合(A)2万で K* が成り立った数（0 のはず）", fails)
    # (4) K* 成立の b で既約な語が単位元にならない
    V = [S[1], S[2], S[3]]
    worst = np.inf
    cnt = 0
    for _ in range(400):
        while True:
            t = random_t(rng.uniform(0.3, 6), rng)
            ok, g = kstar(t)
            if ok:
                break
        B = Bmat(t)
        for _ in range(200):
            L = rng.integers(1, 11)
            M = np.eye(2, dtype=complex)
            for _ in range(L):
                M = M @ V[rng.integers(3)] @ B
            d = min(np.linalg.norm(M - np.eye(2)), np.linalg.norm(M + np.eye(2)))
            worst = min(worst, d)
            cnt += 1
    print("(4) K* 成立の b 400本 × 語 200本: 単位元からの最小距離", worst, "(語数", cnt, ")")


if __name__ == "__main__":
    check()
