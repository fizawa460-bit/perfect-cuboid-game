"""E40: summarise pair_jac.py output.  usage: python3 summarize.py jac1.pkl [jac2.pkl ...]
persistent set = indices kept by the best Mobius after a generic finite base move (minimum over the two moves).
f = |persistent set|, f_lab = labelled points in it (labelled matches are listed first, indices < nlab).
rank = numerical rank of dr/ddelta (sv > 1e-8).  expected rank for an accidental coincidence = min(m - 3, 3)."""
import sys, pickle, collections
import numpy as np

rows = []
for f in sys.argv[1:]:
    rows += pickle.load(open(f, 'rb'))
err = [r for r in rows if 'err' in r]
ok = [r for r in rows if 'err' not in r]
print('pairs', len(rows), 'errors', len(err), collections.Counter(r['err'][:40] for r in err).most_common(3))
tab = collections.Counter()
tab2 = collections.Counter()
for r in ok:
    m = r['j'] + r['h']
    (f1, S1), (f2, S2) = r['fam']
    S = S1 if f1 <= f2 else S2
    S = tuple(sorted(set(S1) & set(S2))) if f1 == f2 and S1 != S2 else S
    flab = sum(1 for k in S if k < r['nlab'])
    rank = int((r['sv'] > 1e-8).sum())
    exp = min(m - 3, 3)
    clustered = r['mind'] < 1e-2
    r['f'], r['flab'], r['rank'] = len(S), flab, rank
    tab[(r['j'], r['h'], 'clustered' if clustered else 'spread', r['same_cover'], flab, len(S) - flab)] += 1
    tab2[(r['j'], rank, exp)] += 1
print('\n(j, h, spread?, same cover?, persistent labelled, persistent unlabelled): count')
for k in sorted(tab):
    print('  ', k, tab[k])
print('\n(j, rank of dr/ddelta, expected rank): count')
for k in sorted(tab2):
    print('  ', k, tab2[k])
pickle.dump(ok, open('/tmp/e40_summary_rows.pkl', 'wb'))
