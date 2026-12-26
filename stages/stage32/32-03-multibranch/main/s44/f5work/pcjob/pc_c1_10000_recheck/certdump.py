# 主張1の区画を、最新の正確な検証器（../../c2N/exact2d.py の solve_any と同じ分枝）で解き直し、
# 全ての葉の証明書を書き出す。止めても同じコマンドで続きから（5分ごとに保存点）。
# 使い方: python3 certdump.py c1_10000_01010111.pkl
# 出力: certs/part_NNNN.jsonl.gz（1行1節点）, summary.txt
#  節点の種類 kind:
#   "empty"  : LP で有理点なし。farkas = y>=0 で sum y_i g_i[:n] = 0, sum y_i g_i[n] = -1（c の各行 g.q+g0>=0 に対して）
#   "leaf"   : F = Σ mu*count（多項式, キー "i,j" は q_i*q_j, i=-1 は定数）。method と cert:
#      handelman : P = Σ_k x_k col_k。列は 0=定数1, 1..m = 行 g_k, その後 (i<=j) の積 g_i*g_j の順。cert = {列番号: x}
#      cg_empty  : rows = 各行を整数係数に丸めたもの（cg_round）。farkas は rows に対して上と同じ形
#      handelman_cg : handelman と同じ形だが、行は rows（cg_round(c)）
#  c = 節点の制約（q は n 変数（この区画は 5）, 各行は n+1 成分 g_0..g_{n-1}, 定数）, mods = [[X, d, r], ...]（X ≡ r mod d）
import sys, os, time, pickle, json, gzip, glob, math
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'c2N'))
import exact2d as E
from exact2d import *
Fr = E.Fr

def handelman_cert(P, cons, n):
    keys = [(-1, -1)] + [(-1, i) for i in range(n)] + [(i, j) for i in range(n) for j in range(i, n)]
    cols = [{(-1, -1): Fr(1)}]
    for c in cons: cols.append(pform(c))
    for i in range(len(cons)):
        for j in range(i, len(cons)):
            cols.append(pmul_aff(cons[i], cons[j]))
    C = [[col.get(k, Fr(0)) for k in keys] for col in cols]
    rhs = [P.get(k, Fr(0)) for k in keys]
    sol = None
    try:
        import numpy as _np
        from fastlp import _simplex_std, feas_basis
        A = _np.array([[float(C[j][i]) for j in range(len(C))] for i in range(len(keys))])
        bb = _np.array([float(x) for x in rhs]); sc = max(1.0, float(_np.abs(bb).max()))
        st, basis = _simplex_std(A, bb / sc, _np.zeros(len(C)))
        if st == 'opt': sol = feas_basis(C, rhs, basis)
    except Exception:
        sol = None
    ok = sol is not None
    if not ok: ok, sol = feas_std(C, rhs)
    if not ok: return None
    R = {}
    for k, x in sol.items(): R = padd(R, cols[k], x)
    assert all(R.get(k, 0) == P.get(k, 0) for k in set(R) | set(P)), 'certificate mismatch'
    assert all(x >= 0 for x in sol.values())
    return {k: x for k, x in sol.items() if x != 0}

def farkas(cons, n):
    cols = [[Fr(x) for x in g[:n]] + [Fr(g[n])] for g in cons]
    ok, sol = feas_std(cols, [Fr(0)] * n + [Fr(-1)])
    if not ok: return None
    tot = [sum(sol.get(k, 0) * cols[k][i] for k in range(len(cols))) for i in range(n + 1)]
    assert all(t == 0 for t in tot[:n]) and tot[n] == -1 and all(x >= 0 for x in sol.values())
    return {k: x for k, x in sol.items() if x != 0}

def s(x): return str(Fr(x))
def sform(g): return [s(x) for x in g]
def spoly(P): return {f'{i},{j}': s(v) for (i, j), v in P.items() if v != 0}
def scert(d): return {str(k): s(v) for k, v in sorted(d.items())}
def smods(kn): return [[sform(k[1]), k[2], v] for k, v in kn.items() if isinstance(k, tuple) and k and k[0] == 'mod']

fn = sys.argv[1]; name = os.path.basename(fn)[:-4]; n = 4
terms, reg = pickle.load(open(fn, 'rb'))
T = gterms_to_q(terms, drop=()); cons = reg_to_cons(reg, drop=())
n = len(cons[0]) - 1
cd = os.path.join(here, 'certs'); os.makedirs(cd, exist_ok=True)
ck = os.path.join(here, name + '.ckpt')
# same term preparation as solve_any
T2 = []
dropped = 0
for mu, nf, rows in T:
    if nf == 2:
        nr = normalize_rows(rows)
        if nr is None:
            if mu > 0: dropped += 1; continue
            raise ValueError('no unimodular normalization for a negative term')
        rows = nr
    T2.append((mu, nf, rows))
T = [(mu, nf, [(tuple(E._z(x) for x in g), tuple(E._z(x) for x in cc)) for g, cc in rows]) for mu, nf, rows in T2]
if os.path.exists(ck):
    stack, nodes, leaves, nempty, fails, part, cnt, t_used = pickle.load(open(ck, 'rb'))
    for f in glob.glob(os.path.join(cd, 'part_*.jsonl.gz')):
        if int(os.path.basename(f)[5:9]) >= part: os.remove(f)
    resumed = True
else:
    for f in glob.glob(os.path.join(cd, 'part_*.jsonl.gz')): os.remove(f)
    stack = [([tuple(E._z(x) for x in g) for g in cons], {})]
    nodes = leaves = nempty = 0; fails = []; part = 0; cnt = {}; t_used = 0.0; resumed = False
t0 = time.time(); t_last = t0
out = gzip.open(os.path.join(cd, f'part_{part:04d}.jsonl.gz'), 'wt')
def save():
    global out, part
    out.close(); part += 1
    pickle.dump((stack, nodes, leaves, nempty, fails, part, cnt, t_used + time.time() - t0), open(ck + '.tmp', 'wb')); os.replace(ck + '.tmp', ck)
    out = gzip.open(os.path.join(cd, f'part_{part:04d}.jsonl.gz'), 'wt')
while stack:
    c, kn = stack.pop(); nodes += 1
    node = Node(c, n, kn)
    if not node.feasible():
        fk = farkas(c, n)
        if fk is None: raise RuntimeError('pruned node without Farkas certificate')
        nempty += 1
        out.write(json.dumps({'id': nodes, 'kind': 'empty', 'c': [sform(g) for g in c], 'farkas': scert(fk)}) + '\n')
        continue
    try:
        F = {}
        for mu, nf, rows in T:
            F = padd(F, count_any(node, nf, rows, n, mu), mu)
    except NeedBranch as nb:
        f = nb.f
        k1 = dict(node.known); k1[f] = 'ge'
        k2 = dict(node.known); k2[f] = 'lt'
        if fint(f):
            stack.append((c + [f], k1)); stack.append((c + [fadd(fscal(f, -1), tuple([Fr(0)] * n + [Fr(-1)]))], k2))
        else:
            stack.append((c + [f], k1)); stack.append((c + [fscal(f, -1)], dict(node.known)))
        continue
    except NeedResidue as nr:
        for r in range(nr.d):
            k1 = dict(node.known); k1[('mod', nr.X, nr.d)] = r
            stack.append((c, k1))
        continue
    leaves += 1
    rec = {'id': nodes, 'kind': 'leaf', 'c': [sform(g) for g in c], 'mods': smods(node.known), 'F': spoly(F)}
    h = handelman_cert(F, c, n)
    if h is not None: rec['method'] = 'handelman'; rec['cert'] = scert(h)
    else:
        R = cg_round(c, n)
        fk = farkas(R, n) if cg_empty(c, n) else None
        if fk is not None: rec['method'] = 'cg_empty'; rec['rows'] = [sform(g) for g in R]; rec['farkas'] = scert(fk)
        else:
            h = handelman_cert(F, R, n)
            if h is not None: rec['method'] = 'handelman_cg'; rec['rows'] = [sform(g) for g in R]; rec['cert'] = scert(h)
            else: rec['method'] = 'FAIL'; fails.append(nodes)
    cnt[rec['method']] = cnt.get(rec['method'], 0) + 1
    out.write(json.dumps(rec) + '\n')
    if leaves % 1000 == 0: print('leaf', leaves, 'nodes', nodes, 'empty', nempty, 'fails', len(fails), 'stack', len(stack), cnt, flush=True)
    if time.time() - t_last > 300: save(); t_last = time.time()
out.close()
sec = round(t_used + time.time() - t0)
line = f'{name} nodes {nodes} leaves {leaves} empty {nempty} fail {len(fails)} left {len(stack)} methods {cnt} dropped_pos_terms {dropped} sec {sec}' + (' resumed' if resumed else '')
open(os.path.join(here, 'summary.txt'), 'w').write(line + '\n' + ('fail ids ' + ' '.join(map(str, fails)) + '\n' if fails else ''))
print(line, flush=True)
if os.path.exists(ck): os.remove(ck)
