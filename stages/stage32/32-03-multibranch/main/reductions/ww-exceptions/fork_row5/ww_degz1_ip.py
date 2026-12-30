#!/usr/bin/env python3
"""主成分どうしが重なり、両脚の脇がすべて ζ の1方向 U* にある（deg ζ=1）W-W の、整数の可否判定（N=id にそろえた後）。
ラベルの組を c（b_c と相方 pc）、A、B とする。b_c が B̄ の外の場合も別に調べる。
Ω（一致しない点）は (脚, ラベル) の多重集合で与える。Ω の点は、同じラベルで偶数個ずつ ζ のきれいな方向に入るか、U* に入る。
条件（どれも記録と監査で使った局所の事実）:
 (C1) Σk_j = 2d_j - 2 を、b_c の上・U_b の外（o）・U_b の中（k'）に分けて数える。
      Ω を含む方向では 脚1 の単純な点 - 脚2 の単純な点 = 2t（t = 脚1 の Ω - 脚2 の Ω を2で割ったもの）なので k2' = k1' + t。
 (C2) 余分な零点 S = Σ_{使える b} k'（各 <= (p-1)/2）。
 (C3) S <= T - c（c は行2・5・6 で 2）、T <= Σ_b min(U* の脚1 の b の単純な点, U* の脚2 の b の相方の単純な点)。
 (C4) U* の中で、ラベルの組 L ごとに 脚1 の単純な点 - 脚1 の U* の L の Ω <= 脚2 の単純な点、逆も。
"""
import itertools, sys

def groupings(omega):
    """omega: list of (leg,label). yield list of groups (each a tuple of indices) placed in clean directions; rest in U*.
    groups: same label, even size >= 2, disjoint."""
    n = len(omega)
    idx = list(range(n))
    res = set()
    def rec(remaining, groups):
        res.add(tuple(sorted(groups)))
        rem = sorted(remaining)
        for size in (2, 4):
            for comb in itertools.combinations(rem, size):
                if len(set(omega[i][1] for i in comb)) != 1: continue
                if groups and comb < groups[-1]: continue
                rec([i for i in rem if i not in comb], groups + [comb])
    rec(idx, [])
    return list(res)

def solve(p, r1, r2, omega, c, verbose=0):
    d1, d2 = p + r1, p + r2; K1, K2 = 2*d1 - 2, 2*d2 - 2; h = (p - 1) // 2
    labs = ['c', 'A', 'B']
    sols = []
    G = groupings(omega)
    for bc_in in (True, False):
        bpts = ['pc', 'A1', 'A2', 'B1', 'B2'] if bc_in else ['c1', 'c2', 'A1', 'A2', 'B1', 'B2']
        lab = {'pc': 'c', 'c1': 'c', 'c2': 'c', 'A1': 'A', 'A2': 'A', 'B1': 'B', 'B2': 'B'}
        part = {'pc': 'bc', 'c1': 'c2', 'c2': 'c1', 'A1': 'A2', 'A2': 'A1', 'B1': 'B2', 'B2': 'B1'}
        nb = len(bpts)
        for groups in G:
            if len(groups) > nb: continue
            # each group occupies a distinct clean direction of its label; need enough directions of that label
            need = {}
            for g in groups:
                L = omega[g[0]][1]; need[L] = need.get(L, 0) + 1
            if any(need.get(L, 0) > sum(1 for b in bpts if lab[b] == L) for L in labs): continue
            ts = [ (sum(1 for i in g if omega[i][0] == 1) - sum(1 for i in g if omega[i][0] == 2)) // 2 for g in groups]
            ungrouped = [i for i in range(len(omega)) if not any(i in g for g in groups)]
            lossU = {(leg, L): sum(1 for i in ungrouped if omega[i] == (leg, L)) for leg in (1, 2) for L in labs}
            for k1c in (range(d1 // 2 + 1) if bc_in else [0]):
              for k2c in (range(d2 // 2 + 1) if bc_in else [0]):
                for o1 in itertools.product(range(r1 // 2 + 1), repeat=nb):
                  for o2 in itertools.product(range(r2 // 2 + 1), repeat=nb):
                    e1, e2 = sum(o1), sum(o2)
                    # grouped directions k1' values
                    for kg in itertools.product(range(h + 1), repeat=len(groups)):
                        if any(not (0 <= k + t <= h) for k, t in zip(kg, ts)): continue
                        usable_k1 = K1 - k1c - e1 - sum(kg)
                        usable_k2 = K2 - k2c - e2 - sum(k + t for k, t in zip(kg, ts))
                        if usable_k1 != usable_k2: continue   # (C1): usable directions have k1'=k2'
                        S = usable_k1; nus = nb - len(groups)
                        if S < 0 or S > h * nus: continue
                        s1 = {b: r1 - 2 * o for b, o in zip(bpts, o1)}; s2 = {b: r2 - 2 * o for b, o in zip(bpts, o2)}
                        if bc_in:
                            s1['bc'] = d1 - 2 * k1c; s2['bc'] = d2 - 2 * k2c
                        allb = bpts + (['bc'] if bc_in else [])
                        T = sum(min(s1[b], s2[part[b]] if part[b] != 'bc' else s2['bc']) for b in bpts)
                        if bc_in: T += min(s1['bc'], s2['pc'])
                        if S > T - c: continue
                        ok = True
                        for L in labs:
                            bl = [b for b in allb if (lab.get(b) == L) or (b == 'bc' and L == 'c')]
                            a1 = sum(s1[b] for b in bl); a2 = sum(s2[b] for b in bl)
                            if a1 - lossU[(1, L)] > a2 or a2 - lossU[(2, L)] > a1: ok = False; break
                        if not ok: continue
                        sols.append((bc_in, groups, k1c, k2c, o1, o2, kg, S, T))
                        if verbose and len(sols) <= verbose: print('   ', sols[-1])
    return sols

ROW = {
  # 行5: Ω は4点すべて χ0（同じラベル）、各脚2点
  'row5': dict(c=2, omegas=lambda: [[(1, x), (1, x), (2, x), (2, x)] for x in 'cAB']),
  # 行2: 脚1 の Ω は χ に1個、脚2 は χ に1個と ψ に2個。χ,ψ はラベルの組 c,A,B のどれか（違う2つ）
  'row2': dict(c=2, omegas=lambda: [[(1, x), (2, x), (2, y), (2, y)] for x in 'cAB' for y in 'cAB' if x != y]),
  # 行6: Ω は {χ,χ,ψ,ψ}、脚1 だけ2点・脚2 だけ2点
  'row6': dict(c=2, omegas=lambda: [om for x in 'cAB' for y in 'cAB' if x != y for om in
                ([(1, x), (1, y), (2, x), (2, y)], [(1, x), (1, x), (2, y), (2, y)])]),
}
if __name__ == '__main__':
    row = sys.argv[1]; p = int(sys.argv[2]); r1 = int(sys.argv[3]); r2 = int(sys.argv[4])
    tot = 0
    for om in ROW[row]['omegas']():
        s = solve(p, r1, r2, om, ROW[row]['c'])
        tot += len(s)
        print(row, 'p=%d r=(%d,%d) Omega=%s : %d' % (p, r1, r2, om, len(s)))
    print('TOTAL', tot)
