# 自宅PC用: 面6つの「斜め線の累積和」を c1<=c2<=c3<=c4<=CMAX のすべてで調べる（1つのジョブ、並列は P プロセス）。
# 使い方（WSL）: gcc -O2 -o fevng fevng.c && python3 run_diag6_pc.py [CMAX=12] [SM=60] [P=12]
# 出力: results.jsonl（c の組ごとに1行、途中で止めても再実行で続きから）、summary.txt
import sys, os, json, gzip, subprocess, itertools
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__))
CMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
SM = int(sys.argv[2]) if len(sys.argv) > 2 else 60
P = int(sys.argv[3]) if len(sys.argv) > 3 else 12
EV = os.path.join(here, 'ev6.txt')
if not os.path.exists(EV):
    with gzip.open(EV + '.gz', 'rb') as fi, open(EV, 'wb') as fo: fo.write(fi.read())
L = [l.split() for l in open(os.path.join(here, 'sk5.txt'))]
HASAB = [('ab' in l[1:]) for l in L]
OUT = os.path.join(here, 'results.jsonl')
def work(c):
    pts = []; lines = []
    for d in range(-SM, SM + 1, 2):
        s0, t0 = max(d, 0), max(-d, 0); Ln = []; j = 0
        while s0 + 2 * j <= SM and t0 + 2 * j <= SM:
            Ln.append((s0 + 2 * j, t0 + 2 * j) + c); j += 1
        lines.append(Ln); pts += Ln
    o = subprocess.run([os.path.join(here, 'fevng'), EV, '6'], input='\n'.join(' '.join(map(str, p)) for p in pts),
                       capture_output=True, text=True).stdout.strip().split('\n')
    if len(o) != len(pts): return {'c': c, 'error': f'got {len(o)} lines for {len(pts)} points'}
    val = {}
    for p, l in zip(pts, o):
        val[p] = {int(x.split(':')[0]): int(x.split(':')[1]) for x in l.split('|')[1].split()}
    totneg = []; zeros = []; noabneg = 0; strmin = {}; ptneg = 0; mintot = None
    for Ln in lines:
        run = {}; tot = 0; noab = 0
        for p in Ln:
            v = val[p]; dv = sum(v.values()); tot += dv; ptneg += dv < 0
            noab += sum(x for g, x in v.items() if not HASAB[g])
            for g, x in v.items():
                run[g] = run.get(g, 0) + x
                if run[g] < strmin.get(g, (0,))[0]: strmin[g] = (run[g], p[:2])
            if tot < 0: totneg.append([p[:2], tot])
            if tot == 0 and any(val[q] for q in Ln[:Ln.index(p) + 1]): zeros.append(p[:2])
            if noab < 0: noabneg += 1
            if mintot is None or tot < mintot[0]: mintot = (tot, p[:2])
    return {'c': c, 'points': len(pts), 'points_delta_neg': ptneg, 'total_running_neg': totneg, 'total_running_zero': zeros[:50],
            'noab_running_neg_count': noabneg, 'struct_running_min': {str(g): v for g, v in strmin.items()}}
if __name__ == '__main__':
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            try: done.add(tuple(json.loads(l)['c']))
            except Exception: pass
    todo = [c for c in itertools.combinations_with_replacement(range(1, CMAX + 1), 4) if c not in done]
    print('c sets to do', len(todo), 'done', len(done), flush=True)
    with Pool(P) as pool, open(OUT, 'a') as fo:
        for k, r in enumerate(pool.imap_unordered(work, todo)):
            fo.write(json.dumps(r) + '\n'); fo.flush()
            if k % 20 == 0: print('done', k + 1, 'of', len(todo), flush=True)
    R = [json.loads(l) for l in open(OUT)]
    err = [r for r in R if 'error' in r]
    neg = [r for r in R if r.get('total_running_neg')]
    s = (f"c sets {len(R)} (CMAX {CMAX}, SM {SM}) errors {len(err)} | c sets with a negative total running sum {len(neg)} | "
         f"points with Δ<0 {sum(r.get('points_delta_neg', 0) for r in R)} | c sets where the no-a-b class alone goes negative "
         f"{sum(1 for r in R if r.get('noab_running_neg_count'))} | structures with a negative running sum somewhere "
         f"{len(set(g for r in R for g in r.get('struct_running_min', {})))}")
    open(os.path.join(here, 'summary.txt'), 'w').write(s + '\n'); print(s, flush=True)
