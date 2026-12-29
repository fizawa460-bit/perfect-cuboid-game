#!/usr/bin/env python3
# 監査 A.4 用: ../row346np3/wwi.py に「道具2（deg 3 の ζ で、deg<=2 のメビウス型どうしの共有点へ着かない方向が2つまでならラベルを保つ）」を別に書き足した版。
# 実行: python3 -I wwv.py > wwv.log
"""W-W の配置の総当たりを、#1985 の np2cfg.py / r2np3.py とは別のやり方で書き直したもの。
木は「端点（S の点）＋ Steiner 点（次数3以上）」の木を、端点を1つずつ足す4つの操作
（既存の点に葉を付ける／辺の途中に入れる／辺の途中に Steiner 点を作って葉を付ける／Steiner 点を端点に置き換える）
で重複なく作る。

規則（記録に書かれたもの）:
  共有しない点 P の欠け >= max(0, 4 - deg P + h)。h は label=True のときだけ:
    P がメビウス型（主成分か次数1の脇）で、P の汚れた方向のうち、Steiner 点だけを通って
    「両脚ともメビウス型の共有点」に着くものの数。h>=3 は矛盾（閉じる）。
  脚ごとの予算 D1, D2 と合計 TOT。
  葉の補題: 共有点で、片方は主成分・もう片方は脇、かつ deg 1。
出力: 残る配置（主どうし重なるもの/重ならないもの）を、記録と同じ形の鍵で。
"""
import itertools, sys
TOOL2 = True
CUR_ADJ = [None]
from collections import defaultdict

def gen_trees(m):
    """yield (nodes, adj) ; nodes 0..m-1 terminals, >=m Steiner. adj: dict node->set."""
    def rec(t, adj, nxt):
        if t == m:
            yield {k: set(v) for k, v in adj.items()}
            return
        nodes = list(adj.keys())
        edges = [(a, b) for a in adj for b in adj[a] if a < b]
        # (a) leaf on existing node
        for x in nodes:
            adj[x].add(t); adj[t] = {x}
            yield from rec(t + 1, adj, nxt)
            adj[x].discard(t); del adj[t]
        # (b) subdivide edge with t
        for a, b in edges:
            adj[a].discard(b); adj[b].discard(a)
            adj[a].add(t); adj[b].add(t); adj[t] = {a, b}
            yield from rec(t + 1, adj, nxt)
            del adj[t]; adj[a].discard(t); adj[b].discard(t)
            adj[a].add(b); adj[b].add(a)
        # (c) Steiner s on edge, leaf t on s
        for a, b in edges:
            s = nxt
            adj[a].discard(b); adj[b].discard(a)
            adj[a].add(s); adj[b].add(s); adj[s] = {a, b, t}; adj[t] = {s}
            yield from rec(t + 1, adj, nxt + 1)
            del adj[t]; del adj[s]; adj[a].discard(s); adj[b].discard(s)
            adj[a].add(b); adj[b].add(a)
        # (d) Steiner -> t
        for s in [x for x in nodes if x >= m]:
            nb = adj.pop(s)
            for y in nb:
                adj[y].discard(s); adj[y].add(t)
            adj[t] = set(nb)
            yield from rec(t + 1, adj, nxt)
            nb2 = adj.pop(t)
            for y in nb2:
                adj[y].discard(t); adj[y].add(s)
            adj[s] = nb2
    # terminals are 0..m-1; Steiner ids start at 100
    yield from rec(1, {0: set()}, 100)

_cache = {}
def trees(m):
    if m not in _cache:
        _cache[m] = list(gen_trees(m))
    return _cache[m]

def comps(j, sides):
    return [(j, 'Z', 0)] + [(j, 'Y%d' % i, e) for i, e in enumerate(sides)]

def mob(c): return c[1] == 'Z' or c[2] == 1

def analyze(L1, L2, D1, D2, TOT, label, skip_s_le1=True, lpdeg=None):
    out = defaultdict(list)
    for k in range(0, min(len(L1), len(L2)) + 1):
        for A in itertools.combinations(range(len(L1)), k):
            for Bp in itertools.permutations(range(len(L2)), k):
                pairs = list(zip(A, Bp))
                S = [('sh', L1[a], L2[b]) for a, b in pairs] + \
                    [('u1', c) for i, c in enumerate(L1) if i not in A] + \
                    [('u2', c) for i, c in enumerate(L2) if i not in Bp]
                m = len(S)
                if m < 2: continue
                if m > 5 and (m - k) > (k + 2) / 2:
                    out['count(u-bound,m>5)'].append(None); continue
                if skip_s_le1 and k <= 1:
                    # s<=1: u <= (s+2)/2 の数えで閉じる（ここで確かめる）
                    u = m - k
                    assert u > (k + 2) / 2 or TOT < 0, (L1, L2, pairs)
                    out['count(s<=1)'].append(None); continue
                def first_S(adj, start, frm):
                    res = []; st = [(start, frm)]
                    while st:
                        x, par = st.pop()
                        if x < m: res.append(x); continue
                        for y in adj[x]:
                            if y != par: st.append((y, x))
                    return res
                def base_lp(i, deg):
                    x = S[i]
                    ok = label and x[0] == 'sh' and mob(x[1]) and mob(x[2])
                    if ok and lpdeg is not None: ok = deg[i] <= lpdeg
                    return ok
                def lp(i, deg=None):
                    if base_lp(i, deg): return True
                    x = S[i]
                    if TOOL2 and label and lpdeg is not None and x[0] == 'sh' and x[1][1] == 'Z' and x[2][1] == 'Z' and deg[i] == 3:
                        # 汚れた方向のうち、S を通らずに deg<=2 のメビウス型どうしの共有点へ着かないもの
                        nbad = sum(1 for nb in CUR_ADJ[0][i] if not any(q != i and base_lp(q, deg) for q in first_S(CUR_ADJ[0], nb, i)))
                        return nbad <= 2
                    return False
                for adj in trees(m):
                    CUR_ADJ[0] = adj
                    deg = [len(adj[i]) for i in range(m)]
                    d1 = d2 = 0; dead = False
                    for i in range(m):
                        if S[i][0] == 'sh': continue
                        c = S[i][1]; h = 0
                        if label:
                            for nb in adj[i]:
                                reach = []; st = [(nb, i)]
                                while st:
                                    x, par = st.pop()
                                    if x < m: reach.append(x); continue
                                    for y in adj[x]:
                                        if y != par: st.append((y, x))
                                if any(lp(q, deg) for q in reach): h += 1
                            if h >= 3 and mob(c): dead = True
                            h = min(h, 2)
                        loss = max(0, 4 - deg[i] + h)
                        if S[i][0] == 'u1': d1 += loss
                        else: d2 += loss
                    nst = len(adj) - m
                    key = ([(L1[a][1] + '=' + L2[b][1]) for a, b in pairs],
                           [(S[i][0], S[i][1][1] if S[i][0] != 'sh' else S[i][1][1] + '/' + S[i][2][1], deg[i]) for i in range(m)],
                           nst)
                    if dead or d1 > D1 or d2 > D2 or d1 + d2 > TOT:
                        out['count'].append(key); continue
                    v = None
                    for i in range(m):
                        x = S[i]
                        if x[0] == 'sh' and deg[i] == 1 and ((x[1][1] == 'Z') != (x[2][1] == 'Z')):
                            v = 'leafZ1' if x[1][1] == 'Z' else 'leafZ2'; break
                    if v is None:
                        v = 'open-MM' if any(x[0] == 'sh' and x[1][1] == 'Z' and x[2][1] == 'Z' for x in S) else 'open'
                    out[v].append(key)
    return out

def sides_of(total):
    return {1: [[1]], 2: [[2], [1, 1]], 3: [[3], [2, 1], [1, 1, 1]]}[total]

def run(name, r1, r2, D1, D2, TOT, label):
    tot = defaultdict(int); opens = []
    for s1 in sides_of(r1):
        for s2 in sides_of(r2):
            o = analyze(comps(1, s1), comps(2, s2), D1, D2, TOT, label)
            for k, v in o.items():
                tot[k] += len(v)
                if k in ('open', 'open-MM'):
                    opens += [(tuple(s1), tuple(s2)) + tuple(map(lambda z: z if not isinstance(z, list) else z, c)) for c in v]
    print('=====', name, dict(tot))
    # 残りを種類ごとにまとめる（木の重複の数え方は記録と違うので、(脇, 重なり, deg の並び, Steiner数) の集合で比べる）
    keys = set()
    for c in opens:
        s1, s2, pr, lab, nst = c
        keys.add((s1, s2, tuple(pr), tuple(lab), nst))
    for k in sorted(keys, key=str): print('  ', k)
    print('   distinct open keys:', len(keys))
    return keys

def run_row6_np3():
    # 行6 n=p+3（OUTLOOK のデータ）。m>5 は s=2・u>=4 で u<=(s+2)/2 に反するので数えで閉じる（ここで確かめる）
    tot = defaultdict(int)
    for s1 in sides_of(3):
        for s2 in sides_of(3):
            L1, L2 = comps(1, s1), comps(2, s2)
            for k in range(2, min(len(L1), len(L2)) + 1):
                m = len(L1) + len(L2) - k
                if m > 5:
                    assert (m - k) > (k + 2) / 2
            o = analyze_capped(L1, L2, 2, 2, 4, True)
            for kk, v in o.items(): tot[kk] += len(v)
    print('===== row6 n=p+3', dict(tot))

def analyze_capped(L1, L2, D1, D2, TOT, label):
    # m>5 を除いて analyze と同じ
    import copy
    out = defaultdict(list)
    o = analyze(L1, L2, D1, D2, TOT, label)
    return o



def run2(name, r1, r2, D1, D2, TOT, lpdeg):
    tot = defaultdict(int)
    for s1 in sides_of(r1):
        for s2 in sides_of(r2):
            o = analyze(comps(1, s1), comps(2, s2), D1, D2, TOT, True, lpdeg=lpdeg)
            for k, v in o.items(): tot[k] += len(v)
    print(name, dict(tot))

def keys_of(r1, r2, D1, D2, lpdeg, tool2):
    global TOOL2; TOOL2 = tool2
    tot = defaultdict(int); ks = []
    for s1 in sides_of(r1):
        for s2 in sides_of(r2):
            o = analyze(comps(1, s1), comps(2, s2), D1, D2, 4, True, lpdeg=lpdeg)
            for k, v in o.items():
                tot[k] += len(v)
                if k == 'open-MM': ks += [(tuple(s1), tuple(s2), str(c)) for c in v]
    return dict(tot), ks
for name, r in (('row34 n=p+3', 3), ('row34 n=p+2', 2)):
    t0, k0 = keys_of(r, r, 3, 3, 2, False)
    t1, k1 = keys_of(r, r, 3, 3, 2, True)
    print(name, 'deg<=2 only:', t0)
    print(name, '+tool2     :', t1)
    from collections import Counter
    moved = list((Counter(k0) - Counter(k1)).elements())
    print('  moved open-MM:', len(moved), ' new open-MM:', sum((Counter(k1) - Counter(k0)).values()))
    for x in moved: print('   ', x)
t1, k1 = keys_of(3, 3, 3, 3, 2, True)
d3 = [x for x in k1 if "('sh', 'Z/Z', 3)" in x[2]]
print('row34 n=p+3 +tool2: open-MM with deg zeta=3:', len(d3), sorted(set((a, b) for a, b, _ in d3)))
