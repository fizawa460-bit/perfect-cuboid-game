#!/usr/bin/env python3
"""補題O の独立な確認（結果: 補題O は偽。4点だけを B̄ へ送る八面体でないメビウスがある。ただし T が各組1点の3点になるものは無い＝補題O′）
旧説明: 補題O の独立な確認: F_{p^2} 上で、B̄ の4点以上を B̄ へ送るメビウス変換は八面体群（B̄ 全体を保つ24個）だけ。
3点の行き先でメビウスは決まるので、B̄ の順序つき3点 → B̄ の順序つき3点 を全部作って調べる。"""
import sys, itertools, importlib.util
spec = importlib.util.spec_from_file_location("d2", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "d2_indep.py"))
d2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d2)
LABEL = [0, 0, 1, 1, 2, 2]
def run(p):
    F = d2.Fp2(p); pts = F.pts(); B = [pts[n] for n in d2.NAMES]
    def eq(x, y): return F.isz(F.sub(F.mul(x[0], y[1]), F.mul(x[1], y[0])))
    def inB(x): return any(eq(x, b) for b in B)
    def mob_from(src, dst):
        # 2x2 matrix M with M src_k ~ dst_k: solve via standard map to (0,inf,1)
        def to_std(a, b, c):
            # T(z) = ((z-a)(c-b))/((z-b)(c-a)) in homogeneous form: matrix
            (a1, a2), (b1, b2), (c1, c2) = a, b, c
            # z-a ~ (a2*z1 - a1*z2) ; rows: [a2, -a1], [b2, -b1]
            r1 = [a2, F.neg(a1)]; r2 = [b2, F.neg(b1)]
            lam = F.sub(F.mul(b2, c1), F.mul(b1, c2))  # (c-b)
            mu = F.sub(F.mul(a2, c1), F.mul(a1, c2))   # (c-a)
            return [[F.mul(lam, r1[0]), F.mul(lam, r1[1])], [F.mul(mu, r2[0]), F.mul(mu, r2[1])]]
        S = to_std(*src); T = to_std(*dst)
        det = F.sub(F.mul(T[0][0], T[1][1]), F.mul(T[0][1], T[1][0]))
        Ti = [[T[1][1], F.neg(T[0][1])], [F.neg(T[1][0]), T[0][0]]]
        M = [[F.add(F.mul(Ti[i][0], S[0][j]), F.mul(Ti[i][1], S[1][j])) for j in range(2)] for i in range(2)]
        return M
    def app(M, x): return (F.add(F.mul(M[0][0], x[0]), F.mul(M[0][1], x[1])), F.add(F.mul(M[1][0], x[0]), F.mul(M[1][1], x[1])))
    def key(M):
        # normalize projective matrix
        flat = [M[0][0], M[0][1], M[1][0], M[1][1]]
        for a in flat:
            if not F.isz(a):
                iv = F.inv(a); return tuple(F.mul(iv, b) for b in flat)
    good = set(); bad = 0
    for src in itertools.permutations(range(6), 3):
        for dst in itertools.permutations(range(6), 3):
            M = mob_from([B[i] for i in src], [B[i] for i in dst])
            imgs = [app(M, b) for b in B]
            nin = sum(1 for x in imgs if inB(x))
            if nin >= 4:
                k = key(M)
                lab = [None]*6
                for idx, x in enumerate(imgs):
                    for jdx, b in enumerate(B):
                        if eq(x, b): lab[idx] = jdx
                T = tuple(idx for idx in range(6) if lab[idx] is not None and LABEL[lab[idx]] == LABEL[idx])
                good.add((k, nin, T))
    allsix = set(k for k, n, T in good if n == 6)
    fourfive = set(k for k, n, T in good if n in (4, 5))
    Tstat = {}
    for k, n, T in good:
        if n in (4, 5):
            typ = (len(T), tuple(sorted(LABEL[t] for t in T)))
            Tstat[typ] = Tstat.get(typ, 0) + 1
    v4 = set(k for k, n, T in good if len(T) == 6)
    return len(allsix), len(fourfive), "T-types among 4/5-point maps:", Tstat, "maps with T=6:", len(v4)
for p in [int(a) for a in sys.argv[1:]]:
    print(p, "maps preserving all of B / maps with exactly 4-5 points into B:", *run(p))
