#!/usr/bin/env python3
"""K* が破れる b について、共役 b' = w b w^-1（または w σ w^-1）で K* が成り立つ
最小の b の個数 c(b') を調べる（数値）。c(b') が有界なら |X| <= 4 c(b') e。

語 w は V4*Z2 の既約な語（σ と b が交互）。b' の b の個数 c = 2 c(w) + 1（b の共役）
または 2 c(w)（σ の共役, w は b で終わる）。
"""
import numpy as np, sys, itertools
sys.path.insert(0, '/tmp/gg2/fork_pingpong')
from kstar import S, Bmat, traces, kstar, random_t

I = 1j
SIG = [S[1], S[2], S[3]]


def words(B, kmax):
    """(c, 行列 b') を c の小さい順に返す"""
    out = []
    # w = σ_{a1} b σ_{a2} b ... σ_{ak+1}? 一般形: w は b の個数 k の既約な語
    # 共役 b': w b w^-1 で w が σ で終わる（b で終わると簡約）
    # w の形: [σ] (b σ)^k  （先頭の σ は有っても無くても V4 対称なので有りに固定）
    for k in range(0, kmax + 1):
        for seq in itertools.product(range(3), repeat=k + 1):
            W = SIG[seq[0]]
            for a in seq[1:]:
                W = W @ B @ SIG[a]
            Wi = np.linalg.inv(W)
            out.append((2 * k + 1, W @ B @ Wi))
        # σ の共役: w = [σ] (b σ)^{k-1} b, k>=1,  σ_j をはさむ
        if k >= 1:
            for seq in itertools.product(range(3), repeat=k):
                W = SIG[seq[0]]
                for a in seq[1:]:
                    W = W @ B @ SIG[a]
                W = W @ B
                Wi = np.linalg.inv(W)
                for j in range(3):
                    out.append((2 * k, W @ SIG[j] @ Wi))
    out.sort(key=lambda z: z[0])
    return out


def min_c(t, kmax=4):
    B = Bmat(t)
    for c, Bp in words(B, kmax):
        tp = traces(Bp)
        # det = 1, 対合
        ok, _ = kstar(tp)
        if ok:
            return c
    return None


def study():
    rng = np.random.default_rng(7)
    rows = []
    # コンパクトに近い: t = x + i y で |y| 小
    print("コンパクトの近く（|y| = ε）: 最小の c（K* を共役で満たす）の分布、k<=4 (c<=9)")
    for eps in [1.0, 0.5, 0.2, 0.1, 0.05, 0.02]:
        cs = []
        for _ in range(60):
            y = rng.normal(size=3)
            y *= eps / np.linalg.norm(y)
            u = rng.normal(size=3)
            u -= np.dot(u, y) / np.dot(y, y) * y
            u /= np.linalg.norm(u)
            t = u * np.sqrt(4 + eps ** 2) + I * y
            if kstar(t)[0]:
                cs.append(1)
            else:
                cs.append(min_c(t))
        none = sum(c is None for c in cs)
        vals = [c for c in cs if c is not None]
        print(f"  ε={eps}: 決まらない(c>9) {none}/60,  c の分布 {np.bincount(vals) if vals else []}")
    print("場合(A) の近く（t_2 = δ, 遠さ |t| ~ T）: 最小の c")
    for T in [3, 10, 30, 100]:
        for dl in [0.3, 0.1, 0.03, 0.01]:
            cs = []
            for _ in range(40):
                # t_1^2 + t_3^2 = 4 - δ^2 , |t_1| ~ T
                d = dl * np.exp(2j * np.pi * rng.random())
                w = np.arccosh(T / 2 + 0j) * (1 if rng.random() < .5 else -1) * 1j + 2j * np.pi * rng.random() * 0
                r = np.sqrt(4 - d ** 2)
                th = rng.normal() * 0.3 + 1j * np.arccosh(T / 2)
                t = np.array([r * np.cos(th), d, r * np.sin(th)])
                if kstar(t)[0]:
                    cs.append(1)
                else:
                    cs.append(min_c(t))
            none = sum(c is None for c in cs)
            vals = [c for c in cs if c is not None]
            print(f"  T≈{T}, |δ|={dl}: |t|={np.linalg.norm(t):.1f} 決まらない {none}/40, c の分布 {np.bincount(vals) if vals else []}")


if __name__ == '__main__':
    study()
